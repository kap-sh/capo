"""Generated from Smithy shape ``com.amazonaws.ec2#CopyVolumesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.volume_list


class CopyVolumesResult(TypedDict, closed=True):
    volumes: NotRequired["capo_ec2.types.volume_list.VolumeList"]
    """<p>Information about the volume copy.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CopyVolumesResult:
    out: CopyVolumesResult = {}  # type: ignore[typeddict-item]
    child_volumes = el.find("volumeSet")
    if child_volumes is not None:
        import capo_ec2.types.volume_list

        out["volumes"] = capo_ec2.types.volume_list._deserialize_ec2_query(
            child_volumes
        )
    return out
