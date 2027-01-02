"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#StartTelemetryQueryRequest``."""

from typing_extensions import TypedDict


class StartTelemetryQueryRequest(TypedDict, closed=True):
    query_string: "str"
    """The query string to execute."""
    session_id: "str"
    """The unique ID of the session."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartTelemetryQueryRequest) -> dict:
    out: dict = {}
    out["queryString"] = value["query_string"]
    out["sessionId"] = value["session_id"]
    return out
