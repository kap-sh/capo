"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateAccountModelsResult``."""

from typing_extensions import TypedDict


class DisassociateAccountModelsResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DisassociateAccountModelsResult) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> DisassociateAccountModelsResult:
    out: DisassociateAccountModelsResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DisassociateAccountModelsResult) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DisassociateAccountModelsResult:
    out: DisassociateAccountModelsResult = {}  # type: ignore[typeddict-item]
    return out
