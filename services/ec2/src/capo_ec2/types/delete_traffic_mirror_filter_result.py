"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteTrafficMirrorFilterResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class DeleteTrafficMirrorFilterResult(TypedDict, closed=True):
    traffic_mirror_filter_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Traffic Mirror filter.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteTrafficMirrorFilterResult:
    out: DeleteTrafficMirrorFilterResult = {}  # type: ignore[typeddict-item]
    child_traffic_mirror_filter_id = el.find("trafficMirrorFilterId")
    if child_traffic_mirror_filter_id is not None:
        out["traffic_mirror_filter_id"] = str(child_traffic_mirror_filter_id.text or "")
    return out
