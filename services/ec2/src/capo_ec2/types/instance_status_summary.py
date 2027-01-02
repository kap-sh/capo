"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_status_details_list
    import capo_ec2.types.summary_status


class InstanceStatusSummary(TypedDict, closed=True):
    details: NotRequired[
        "capo_ec2.types.instance_status_details_list.InstanceStatusDetailsList"
    ]
    """<p>The system instance health or application instance health.</p>"""
    status: NotRequired["capo_ec2.types.summary_status.SummaryStatus"]
    """<p>The status.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceStatusSummary:
    out: InstanceStatusSummary = {}  # type: ignore[typeddict-item]
    child_details = el.find("details")
    if child_details is not None:
        import capo_ec2.types.instance_status_details_list

        out["details"] = (
            capo_ec2.types.instance_status_details_list._deserialize_ec2_query(
                child_details
            )
        )
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.summary_status

        out["status"] = capo_ec2.types.summary_status._deserialize_ec2_query(
            child_status
        )
    return out
