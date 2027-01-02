"""Generated from Smithy shape ``com.amazonaws.customerprofiles#PutSegmentSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.schedule_configuration
    import capo_customer_profiles.types.segment_subscription_status
    import capo_customer_profiles.types.timestamp


class PutSegmentSubscriptionResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_customer_profiles.types.segment_subscription_status.SegmentSubscriptionStatus"
    ]
    """<p>The current lifecycle status of the subscription. The following are valid values: </p> <ul> <li> <p> <b>STARTING</b>: Initial snapshot is in progress. </p> </li> <li> <p> <b>RUNNING</b>: Notifications are active and running. </p> </li> <li> <p> <b>STOPPED</b>: Notifications have been stopped. </p> </li> <li> <p> <b>FAILED</b>: Notifications failed (for example, the Amazon Kinesis data stream became inaccessible). </p> </li> </ul>"""
    schedule_configuration: NotRequired[
        "capo_customer_profiles.types.schedule_configuration.ScheduleConfiguration"
    ]
    """<p>The schedule configuration for the subscription, if configured. </p>"""
    started_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp of when the subscription was started. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutSegmentSubscriptionResponse:
    out: PutSegmentSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_customer_profiles.types.segment_subscription_status

        out["status"] = (
            capo_customer_profiles.types.segment_subscription_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("ScheduleConfiguration") is not None:
        import capo_customer_profiles.types.schedule_configuration

        out["schedule_configuration"] = (
            capo_customer_profiles.types.schedule_configuration._deserialize_json(
                data["ScheduleConfiguration"]
            )
        )
    if data.get("StartedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["started_at"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["StartedAt"]
        )
    return out
