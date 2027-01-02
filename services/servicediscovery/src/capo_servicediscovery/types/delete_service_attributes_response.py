"""Generated from Smithy shape ``com.amazonaws.servicediscovery#DeleteServiceAttributesResponse``."""

from typing_extensions import TypedDict


class DeleteServiceAttributesResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteServiceAttributesResponse:
    out: DeleteServiceAttributesResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteServiceAttributesResponse:
    out: DeleteServiceAttributesResponse = {}  # type: ignore[typeddict-item]
    return out
