"""Generated from Smithy shape ``com.amazonaws.eventbridge#PutPartnerEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.integer
    import capo_eventbridge.types.put_partner_events_result_entry_list


class PutPartnerEventsResponse(TypedDict, closed=True):
    failed_entry_count: "capo_eventbridge.types.integer.Integer"
    """<p>The number of events from this operation that could not be written to the partner event bus.</p>"""
    entries: NotRequired[
        "capo_eventbridge.types.put_partner_events_result_entry_list.PutPartnerEventsResultEntryList"
    ]
    """<p>The results for each event entry the partner submitted in this request. If the event was successfully submitted, the entry has the event ID in it. Otherwise, you can use the error code and error message to identify the problem with the entry.</p> <p>For each record, the index of the response element is the same as the index in the request array.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutPartnerEventsResponse:
    out: PutPartnerEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedEntryCount") is not None:
        out["failed_entry_count"] = data["FailedEntryCount"]
    else:
        out["failed_entry_count"] = 0
    if data.get("Entries") is not None:
        import capo_eventbridge.types.put_partner_events_result_entry_list

        out["entries"] = (
            capo_eventbridge.types.put_partner_events_result_entry_list._deserialize_aws_json_1_1(
                data["Entries"]
            )
        )
    return out
