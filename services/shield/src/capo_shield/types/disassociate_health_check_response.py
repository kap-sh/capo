"""Generated from Smithy shape ``com.amazonaws.shield#DisassociateHealthCheckResponse``."""

from typing_extensions import TypedDict


class DisassociateHealthCheckResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateHealthCheckResponse:
    out: DisassociateHealthCheckResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DisassociateHealthCheckResponse:
    out: DisassociateHealthCheckResponse = {}  # type: ignore[typeddict-item]
    return out
