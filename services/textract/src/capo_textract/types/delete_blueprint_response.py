"""Generated from Smithy shape ``com.amazonaws.textract#DeleteBlueprintResponse``."""

from typing_extensions import TypedDict


class DeleteBlueprintResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteBlueprintResponse) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteBlueprintResponse:
    out: DeleteBlueprintResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteBlueprintResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteBlueprintResponse:
    out: DeleteBlueprintResponse = {}  # type: ignore[typeddict-item]
    return out
