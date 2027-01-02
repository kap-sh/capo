"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateWorkspaceModelsResult``."""

from typing_extensions import TypedDict


class DisassociateWorkspaceModelsResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateWorkspaceModelsResult:
    out: DisassociateWorkspaceModelsResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DisassociateWorkspaceModelsResult:
    out: DisassociateWorkspaceModelsResult = {}  # type: ignore[typeddict-item]
    return out
