"""Generated from Smithy shape ``com.amazonaws.wafv2#ListEventsByWebACLResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.event_detail_summary_list
    import capo_wafv2.types.event_next_marker


class ListEventsByWebACLResponse(TypedDict, closed=True):
    events: "capo_wafv2.types.event_detail_summary_list.EventDetailSummaryList"
    """<p>The list of event summaries.</p>"""
    next_marker: NotRequired["capo_wafv2.types.event_next_marker.EventNextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListEventsByWebACLResponse) -> dict:
    out: dict = {}
    import capo_wafv2.types.event_detail_summary_list

    out["Events"] = capo_wafv2.types.event_detail_summary_list.serialize_aws_json_1_1(
        value["events"]
    )
    if "next_marker" in value:
        out["NextMarker"] = value["next_marker"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListEventsByWebACLResponse:
    out: ListEventsByWebACLResponse = {}  # type: ignore[typeddict-item]
    if data.get("Events") is not None:
        import capo_wafv2.types.event_detail_summary_list

        out["events"] = (
            capo_wafv2.types.event_detail_summary_list.deserialize_aws_json_1_1(
                data["Events"]
            )
        )
    else:
        out["events"] = []
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
