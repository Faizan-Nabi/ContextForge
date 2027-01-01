"""Sends traces to Langfuse, so we can see every AI call in the dashboard.

One question from a user = one trace:

    answer-question          (trace_question)
      |- embed-text          (traced_embed)
      |- generate-answer     (traced_converse)
"""
import json
from contextlib import contextmanager
from functools import lru_cache

from langfuse import Langfuse, propagate_attributes

from app.config import get_settings


@lru_cache()
def get_langfuse():
    """Connect to Langfuse once and reuse the connection."""
    s = get_settings()
    return Langfuse(
        public_key=s.langfuse_public_key,
        secret_key=s.langfuse_secret_key,
        base_url=s.langfuse_base_url,
        environment=s.langfuse_environment,
    )


@contextmanager
def trace_question(question, user_id=None, conversation_id=None, tenant_id=None):
    """Group everything that happens for one question into one trace."""
    metadata = {"tenant_id": tenant_id} if tenant_id else None

    with propagate_attributes(user_id=user_id, session_id=conversation_id, metadata=metadata):
        with get_langfuse().start_as_current_observation(
            name="answer-question", as_type="chain", input=question
        ) as trace:
            yield trace


def traced_embed(bedrock, text, model_id, body):
    """Call the embedding model and record the text, model and tokens."""
    with get_langfuse().start_as_current_observation(
        name="embed-text", as_type="embedding", model=model_id, input=text
    ) as step:
        response = bedrock.invoke_model(modelId=model_id, body=body)
        data = json.loads(response["body"].read())

        # Save the size only: 1024 numbers are not useful to read
        step.update(
            output={"dimensions": len(data["embedding"])},
            usage_details={"input": data.get("inputTextTokenCount", 0)},
        )
        return data["embedding"]


def traced_converse(bedrock, model_id, system, prompt, config):
    """Call the chat model and record the prompt, answer, model and tokens."""
    with get_langfuse().start_as_current_observation(
        name="generate-answer",
        as_type="generation",
        model=model_id,
        model_parameters=config,
        input=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
    ) as step:
        response = bedrock.converse(
            modelId=model_id,
            system=[{"text": system}],
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig=config,
        )
        answer = "".join(x.get("text", "") for x in response["output"]["message"]["content"])

        step.update(
            output={"role": "assistant", "content": answer},
            usage_details={
                "input": response["usage"]["inputTokens"],
                "output": response["usage"]["outputTokens"],
            },
            metadata={"stop_reason": response.get("stopReason")},
        )
        return answer
