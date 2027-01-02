"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PutEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.put_events_request_entry_list


class PutEventsRequest(TypedDict, closed=True):
    entries: "capo_cloudwatch_events.types.put_events_request_entry_list.PutEventsRequestEntryList"
    """<p>The entry that defines an event in your system. You can specify several parameters for the entry such as the source and type of the event, resources associated with the event, and so on.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutEventsRequest) -> dict:
    out: dict = {}
    import capo_cloudwatch_events.types.put_events_request_entry_list

    out["Entries"] = (
        capo_cloudwatch_events.types.put_events_request_entry_list._serialize_aws_json_1_1(
            value["entries"]
        )
    )
    return out
