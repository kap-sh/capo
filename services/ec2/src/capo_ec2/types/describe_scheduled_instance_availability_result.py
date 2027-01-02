"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeScheduledInstanceAvailabilityResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.scheduled_instance_availability_set
    import capo_ec2.types.string


class DescribeScheduledInstanceAvailabilityResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token required to retrieve the next set of results. This value is <code>null</code> when there are no more results to return.</p>"""
    scheduled_instance_availability_set: NotRequired[
        "capo_ec2.types.scheduled_instance_availability_set.ScheduledInstanceAvailabilitySet"
    ]
    """<p>Information about the available Scheduled Instances.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeScheduledInstanceAvailabilityResult:
    out: DescribeScheduledInstanceAvailabilityResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_scheduled_instance_availability_set = el.find(
        "scheduledInstanceAvailabilitySet"
    )
    if child_scheduled_instance_availability_set is not None:
        import capo_ec2.types.scheduled_instance_availability_set

        out["scheduled_instance_availability_set"] = (
            capo_ec2.types.scheduled_instance_availability_set._deserialize_ec2_query(
                child_scheduled_instance_availability_set
            )
        )
    return out
