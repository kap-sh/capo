"""Generated from Smithy shape ``com.amazonaws.snowball#CancelClusterResult``."""

from typing_extensions import TypedDict


class CancelClusterResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelClusterResult:
    out: CancelClusterResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CancelClusterResult:
    out: CancelClusterResult = {}  # type: ignore[typeddict-item]
    return out
