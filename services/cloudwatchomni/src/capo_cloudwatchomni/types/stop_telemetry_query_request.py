"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#StopTelemetryQueryRequest``."""

from typing_extensions import TypedDict


class StopTelemetryQueryRequest(TypedDict, closed=True):
    query_id: "str"
    """The unique ID of the query."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopTelemetryQueryRequest) -> dict:
    out: dict = {}
    out["queryId"] = value["query_id"]
    return out
