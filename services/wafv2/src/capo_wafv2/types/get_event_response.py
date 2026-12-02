"""Generated from Smithy shape ``com.amazonaws.wafv2#GetEventResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.event_detail_summary


class GetEventResponse(TypedDict, closed=True):
    event: NotRequired["capo_wafv2.types.event_detail_summary.EventDetailSummary"]
    """<p>The details of the event.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetEventResponse) -> dict:
    out: dict = {}
    if "event" in value:
        import capo_wafv2.types.event_detail_summary

        out["Event"] = capo_wafv2.types.event_detail_summary.serialize_aws_json_1_1(
            value["event"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetEventResponse:
    out: GetEventResponse = {}  # type: ignore[typeddict-item]
    if data.get("Event") is not None:
        import capo_wafv2.types.event_detail_summary

        out["event"] = capo_wafv2.types.event_detail_summary.deserialize_aws_json_1_1(
            data["Event"]
        )
    return out
