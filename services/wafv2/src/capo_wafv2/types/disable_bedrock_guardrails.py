"""Generated from Smithy shape ``com.amazonaws.wafv2#DisableBedrockGuardrails``."""

from typing_extensions import TypedDict


class DisableBedrockGuardrails(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisableBedrockGuardrails) -> dict:
    out: dict = {}
    return out


def _deserialize_aws_json_1_1(data: dict) -> DisableBedrockGuardrails:
    out: DisableBedrockGuardrails = {}  # type: ignore[typeddict-item]
    return out
