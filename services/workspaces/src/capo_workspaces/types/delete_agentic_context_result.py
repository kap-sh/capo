"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteAgenticContextResult``."""

from typing_extensions import TypedDict


class DeleteAgenticContextResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteAgenticContextResult) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteAgenticContextResult:
    out: DeleteAgenticContextResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteAgenticContextResult) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteAgenticContextResult:
    out: DeleteAgenticContextResult = {}  # type: ignore[typeddict-item]
    return out
