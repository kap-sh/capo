"""Generated from Smithy shape ``com.amazonaws.ec2#HistoryRecordEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.event_information
    import capo_ec2.types.fleet_event_type


class HistoryRecordEntry(TypedDict, closed=True):
    event_information: NotRequired["capo_ec2.types.event_information.EventInformation"]
    """<p>Information about the event.</p>"""
    event_type: NotRequired["capo_ec2.types.fleet_event_type.FleetEventType"]
    """<p>The event type.</p>"""
    timestamp: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The date and time of the event, in UTC format (for example, <i>YYYY</i>-<i>MM</i>-<i>DD</i>T<i>HH</i>:<i>MM</i>:<i>SS</i>Z).</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> HistoryRecordEntry:
    out: HistoryRecordEntry = {}  # type: ignore[typeddict-item]
    child_event_information = el.find("eventInformation")
    if child_event_information is not None:
        import capo_ec2.types.event_information

        out["event_information"] = (
            capo_ec2.types.event_information._deserialize_ec2_query(
                child_event_information
            )
        )
    child_event_type = el.find("eventType")
    if child_event_type is not None:
        import capo_ec2.types.fleet_event_type

        out["event_type"] = capo_ec2.types.fleet_event_type._deserialize_ec2_query(
            child_event_type
        )
    child_timestamp = el.find("timestamp")
    if child_timestamp is not None:
        import capo_ec2.types.date_time

        out["timestamp"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_timestamp
        )
    return out
