"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PutEventsRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.put_events_request_entry

PutEventsRequestEntryList: TypeAlias = list[
    "capo_cloudwatch_events.types.put_events_request_entry.PutEventsRequestEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutEventsRequestEntryList) -> list:
    import capo_cloudwatch_events.types.put_events_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.put_events_request_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out
