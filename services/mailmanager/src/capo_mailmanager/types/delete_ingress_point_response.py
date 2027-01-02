"""Generated from Smithy shape ``com.amazonaws.mailmanager#DeleteIngressPointResponse``."""

from typing_extensions import TypedDict


class DeleteIngressPointResponse(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteIngressPointResponse:
    out: DeleteIngressPointResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteIngressPointResponse:
    out: DeleteIngressPointResponse = {}  # type: ignore[typeddict-item]
    return out
