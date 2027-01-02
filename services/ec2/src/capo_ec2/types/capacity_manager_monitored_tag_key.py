"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityManagerMonitoredTagKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_manager_monitored_tag_key_status
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.string


class CapacityManagerMonitoredTagKey(TypedDict, closed=True):
    tag_key: NotRequired["capo_ec2.types.string.String"]
    """<p> The tag key being monitored. </p>"""
    status: NotRequired[
        "capo_ec2.types.capacity_manager_monitored_tag_key_status.CapacityManagerMonitoredTagKeyStatus"
    ]
    """<p> The current status of the monitored tag key. Valid values are <code>activating</code>, <code>activated</code>, <code>deactivating</code>, and <code>suspended</code>. </p>"""
    status_message: NotRequired["capo_ec2.types.string.String"]
    """<p> A message providing additional details about the current status of the monitored tag key. </p>"""
    capacity_manager_provided: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p> Indicates whether this tag key is provided by Capacity Manager by default, rather than being user-activated. </p>"""
    earliest_datapoint_timestamp: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p> The earliest timestamp from which tag data is available for queries, in UTC ISO 8601 format. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityManagerMonitoredTagKey:
    out: CapacityManagerMonitoredTagKey = {}  # type: ignore[typeddict-item]
    child_tag_key = el.find("tagKey")
    if child_tag_key is not None:
        out["tag_key"] = str(child_tag_key.text or "")
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.capacity_manager_monitored_tag_key_status

        out["status"] = (
            capo_ec2.types.capacity_manager_monitored_tag_key_status._deserialize_ec2_query(
                child_status
            )
        )
    child_status_message = el.find("statusMessage")
    if child_status_message is not None:
        out["status_message"] = str(child_status_message.text or "")
    child_capacity_manager_provided = el.find("capacityManagerProvided")
    if child_capacity_manager_provided is not None:
        out["capacity_manager_provided"] = (
            child_capacity_manager_provided.text or ""
        ).lower() == "true"
    child_earliest_datapoint_timestamp = el.find("earliestDatapointTimestamp")
    if child_earliest_datapoint_timestamp is not None:
        import capo_ec2.types.millisecond_date_time

        out["earliest_datapoint_timestamp"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_earliest_datapoint_timestamp
            )
        )
    return out
