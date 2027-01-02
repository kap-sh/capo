"""Generated from Smithy shape ``com.amazonaws.appstream#DisassociateFleetResult``."""

from typing_extensions import TypedDict


class DisassociateFleetResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateFleetResult:
    out: DisassociateFleetResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DisassociateFleetResult:
    out: DisassociateFleetResult = {}  # type: ignore[typeddict-item]
    return out
