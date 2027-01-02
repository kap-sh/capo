"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeStatusInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.volume_status_details_list
    import capo_ec2.types.volume_status_info_status


class VolumeStatusInfo(TypedDict, closed=True):
    details: NotRequired[
        "capo_ec2.types.volume_status_details_list.VolumeStatusDetailsList"
    ]
    """<p>The details of the volume status.</p>"""
    status: NotRequired[
        "capo_ec2.types.volume_status_info_status.VolumeStatusInfoStatus"
    ]
    """<p>The status of the volume.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VolumeStatusInfo:
    out: VolumeStatusInfo = {}  # type: ignore[typeddict-item]
    child_details = el.find("details")
    if child_details is not None:
        import capo_ec2.types.volume_status_details_list

        out["details"] = (
            capo_ec2.types.volume_status_details_list._deserialize_ec2_query(
                child_details
            )
        )
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.volume_status_info_status

        out["status"] = capo_ec2.types.volume_status_info_status._deserialize_ec2_query(
            child_status
        )
    return out
