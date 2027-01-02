"""Generated from Smithy shape ``com.amazonaws.rds#CustomDBEngineVersionAMI``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string


class CustomDBEngineVersionAMI(TypedDict, closed=True):
    image_id: NotRequired["capo_rds.types.string.String"]
    """<p>A value that indicates the ID of the AMI.</p>"""
    status: NotRequired["capo_rds.types.string.String"]
    """<p>A value that indicates the status of a custom engine version (CEV).</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CustomDBEngineVersionAMI:
    out: CustomDBEngineVersionAMI = {}  # type: ignore[typeddict-item]
    child_image_id = el.find("ImageId")
    if child_image_id is not None:
        out["image_id"] = str(child_image_id.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    return out
