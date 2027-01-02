"""Generated from Smithy shape ``com.amazonaws.ec2#SuccessfulSuppressionResponseObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_id
    import capo_ec2.types.millisecond_date_time


class SuccessfulSuppressionResponseObject(TypedDict, closed=True):
    instance_id: NotRequired["capo_ec2.types.instance_id.InstanceId"]
    """<p>The ID of the instance.</p>"""
    suppress_at: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p>The date and time when suppression started.</p>"""
    resume_at: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p>The date and time when suppression ends and health checks resume.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SuccessfulSuppressionResponseObject:
    out: SuccessfulSuppressionResponseObject = {}  # type: ignore[typeddict-item]
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_suppress_at = el.find("suppressAt")
    if child_suppress_at is not None:
        import capo_ec2.types.millisecond_date_time

        out["suppress_at"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_suppress_at
            )
        )
    child_resume_at = el.find("resumeAt")
    if child_resume_at is not None:
        import capo_ec2.types.millisecond_date_time

        out["resume_at"] = capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
            child_resume_at
        )
    return out
