"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PutPartnerEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.put_partner_events_request_entry_list


class PutPartnerEventsRequest(TypedDict, closed=True):
    entries: "capo_cloudwatch_events.types.put_partner_events_request_entry_list.PutPartnerEventsRequestEntryList"
    """<p>The list of events to write to the event bus.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutPartnerEventsRequest) -> dict:
    out: dict = {}
    import capo_cloudwatch_events.types.put_partner_events_request_entry_list

    out["Entries"] = (
        capo_cloudwatch_events.types.put_partner_events_request_entry_list._serialize_aws_json_1_1(
            value["entries"]
        )
    )
    return out
