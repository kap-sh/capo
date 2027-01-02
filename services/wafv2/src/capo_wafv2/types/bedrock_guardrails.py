"""Generated from Smithy shape ``com.amazonaws.wafv2#BedrockGuardrails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.bedrock_guardrails_request_and_response
    import capo_wafv2.types.bedrock_guardrails_request_only
    import capo_wafv2.types.disable_bedrock_guardrails


class BedrockGuardrails(TypedDict, closed=True):
    disable: NotRequired[
        "capo_wafv2.types.disable_bedrock_guardrails.DisableBedrockGuardrails"
    ]
    """<p>Turns off the use of Amazon Bedrock Guardrails. The rule group continues to run its own inspections. </p> <p>JSON specification: <code>"Disable": {}</code> </p>"""
    protect_request_only: NotRequired[
        "capo_wafv2.types.bedrock_guardrails_request_only.BedrockGuardrailsRequestOnly"
    ]
    """<p>Uses Amazon Bedrock Guardrails to inspect web requests. </p>"""
    protect_request_and_response: NotRequired[
        "capo_wafv2.types.bedrock_guardrails_request_and_response.BedrockGuardrailsRequestAndResponse"
    ]
    """<p>Uses Amazon Bedrock Guardrails to inspect web requests and the responses to them. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BedrockGuardrails) -> dict:
    out: dict = {}
    if "disable" in value:
        import capo_wafv2.types.disable_bedrock_guardrails

        out["Disable"] = (
            capo_wafv2.types.disable_bedrock_guardrails._serialize_aws_json_1_1(
                value["disable"]
            )
        )
    if "protect_request_only" in value:
        import capo_wafv2.types.bedrock_guardrails_request_only

        out["ProtectRequestOnly"] = (
            capo_wafv2.types.bedrock_guardrails_request_only._serialize_aws_json_1_1(
                value["protect_request_only"]
            )
        )
    if "protect_request_and_response" in value:
        import capo_wafv2.types.bedrock_guardrails_request_and_response

        out["ProtectRequestAndResponse"] = (
            capo_wafv2.types.bedrock_guardrails_request_and_response._serialize_aws_json_1_1(
                value["protect_request_and_response"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> BedrockGuardrails:
    out: BedrockGuardrails = {}  # type: ignore[typeddict-item]
    if data.get("Disable") is not None:
        import capo_wafv2.types.disable_bedrock_guardrails

        out["disable"] = (
            capo_wafv2.types.disable_bedrock_guardrails._deserialize_aws_json_1_1(
                data["Disable"]
            )
        )
    if data.get("ProtectRequestOnly") is not None:
        import capo_wafv2.types.bedrock_guardrails_request_only

        out["protect_request_only"] = (
            capo_wafv2.types.bedrock_guardrails_request_only._deserialize_aws_json_1_1(
                data["ProtectRequestOnly"]
            )
        )
    if data.get("ProtectRequestAndResponse") is not None:
        import capo_wafv2.types.bedrock_guardrails_request_and_response

        out["protect_request_and_response"] = (
            capo_wafv2.types.bedrock_guardrails_request_and_response._deserialize_aws_json_1_1(
                data["ProtectRequestAndResponse"]
            )
        )
    return out
