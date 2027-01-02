"""Generated from Smithy shape ``com.amazonaws.customerprofiles#PutSegmentSubscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.schedule_configuration


class PutSegmentSubscriptionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    segment_definition_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the segment definition. </p>"""
    schedule_configuration: NotRequired[
        "capo_customer_profiles.types.schedule_configuration.ScheduleConfiguration"
    ]
    """<p>The optional schedule configuration that controls how often membership snapshots are run. If not provided, the subscription defaults to a 24-hour interval. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutSegmentSubscriptionRequest) -> dict:
    out: dict = {}
    if "schedule_configuration" in value:
        import capo_customer_profiles.types.schedule_configuration

        out["ScheduleConfiguration"] = (
            capo_customer_profiles.types.schedule_configuration._serialize_json(
                value["schedule_configuration"]
            )
        )
    return out
