"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListAlertsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_summary_list
    import capo_cloudwatchomni.types.next_token


class ListAlertsOutput(TypedDict, closed=True):
    items: "capo_cloudwatchomni.types.alert_summary_list.AlertSummaryList"
    """The list of alert summaries."""
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results, or null if there are no more results."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAlertsOutput:
    out: ListAlertsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cloudwatchomni.types.alert_summary_list

        out["items"] = capo_cloudwatchomni.types.alert_summary_list._deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
