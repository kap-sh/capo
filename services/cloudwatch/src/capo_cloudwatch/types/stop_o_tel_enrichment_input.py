"""Generated from Smithy shape ``com.amazonaws.cloudwatch#StopOTelEnrichmentInput``."""

from typing_extensions import TypedDict


class StopOTelEnrichmentInput(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StopOTelEnrichmentInput) -> dict:
    out: dict = {}
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: StopOTelEnrichmentInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pass


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopOTelEnrichmentInput) -> dict:
    out: dict = {}
    return out
