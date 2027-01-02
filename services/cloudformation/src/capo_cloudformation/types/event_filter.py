"""Generated from Smithy shape ``com.amazonaws.cloudformation#EventFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.failed_events_filter


class EventFilter(TypedDict, closed=True):
    failed_events: NotRequired[
        "capo_cloudformation.types.failed_events_filter.FailedEventsFilter"
    ]
    """<p>When set to true, only returns failed events within the operation. This helps quickly identify root causes for a failed operation.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: EventFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "failed_events" in value:
        pairs.append(
            (f"{key_prefix}FailedEvents", "true" if value["failed_events"] else "false")
        )
