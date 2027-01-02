"""Generated from Smithy shape ``com.amazonaws.codepipeline#DeleteWebhookOutput``."""

from typing_extensions import TypedDict


class DeleteWebhookOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteWebhookOutput:
    out: DeleteWebhookOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteWebhookOutput:
    out: DeleteWebhookOutput = {}  # type: ignore[typeddict-item]
    return out
