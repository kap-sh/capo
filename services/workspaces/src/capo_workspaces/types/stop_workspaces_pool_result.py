"""Generated from Smithy shape ``com.amazonaws.workspaces#StopWorkspacesPoolResult``."""

from typing_extensions import TypedDict


class StopWorkspacesPoolResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StopWorkspacesPoolResult:
    out: StopWorkspacesPoolResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StopWorkspacesPoolResult:
    out: StopWorkspacesPoolResult = {}  # type: ignore[typeddict-item]
    return out
