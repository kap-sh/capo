"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateAccountModelsResult``."""

from typing_extensions import TypedDict


class DisassociateAccountModelsResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateAccountModelsResult:
    out: DisassociateAccountModelsResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DisassociateAccountModelsResult:
    out: DisassociateAccountModelsResult = {}  # type: ignore[typeddict-item]
    return out
