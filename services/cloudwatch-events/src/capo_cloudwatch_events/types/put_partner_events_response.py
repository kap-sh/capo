"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PutPartnerEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.integer
    import capo_cloudwatch_events.types.put_partner_events_result_entry_list


class PutPartnerEventsResponse(TypedDict, closed=True):
    failed_entry_count: "capo_cloudwatch_events.types.integer.Integer"
    """<p>The number of events from this operation that could not be written to the partner event bus.</p>"""
    entries: NotRequired[
        "capo_cloudwatch_events.types.put_partner_events_result_entry_list.PutPartnerEventsResultEntryList"
    ]
    """<p>The list of events from this operation that were successfully written to the partner event bus.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutPartnerEventsResponse:
    out: PutPartnerEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedEntryCount") is not None:
        out["failed_entry_count"] = data["FailedEntryCount"]
    else:
        out["failed_entry_count"] = 0
    if data.get("Entries") is not None:
        import capo_cloudwatch_events.types.put_partner_events_result_entry_list

        out["entries"] = (
            capo_cloudwatch_events.types.put_partner_events_result_entry_list._deserialize_aws_json_1_1(
                data["Entries"]
            )
        )
    return out
