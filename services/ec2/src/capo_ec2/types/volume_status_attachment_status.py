"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeStatusAttachmentStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class VolumeStatusAttachmentStatus(TypedDict, closed=True):
    io_performance: NotRequired["capo_ec2.types.string.String"]
    """<p>The maximum IOPS supported by the attached instance.</p>"""
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the attached instance.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VolumeStatusAttachmentStatus:
    out: VolumeStatusAttachmentStatus = {}  # type: ignore[typeddict-item]
    child_io_performance = el.find("ioPerformance")
    if child_io_performance is not None:
        out["io_performance"] = str(child_io_performance.text or "")
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    return out
