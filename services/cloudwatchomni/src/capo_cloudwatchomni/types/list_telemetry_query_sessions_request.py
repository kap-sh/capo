"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListTelemetryQuerySessionsRequest``."""

from typing_extensions import NotRequired, TypedDict


class ListTelemetryQuerySessionsRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """A token to retrieve the next page of results."""
    max_results: NotRequired["int"]
    """The maximum number of sessions to return per page."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListTelemetryQuerySessionsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
