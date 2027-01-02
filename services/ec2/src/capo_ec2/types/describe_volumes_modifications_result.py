"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVolumesModificationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.volume_modification_list


class DescribeVolumesModificationsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    volumes_modifications: NotRequired[
        "capo_ec2.types.volume_modification_list.VolumeModificationList"
    ]
    """<p>Information about the volume modifications.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVolumesModificationsResult:
    out: DescribeVolumesModificationsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_volumes_modifications = el.find("volumeModificationSet")
    if child_volumes_modifications is not None:
        import capo_ec2.types.volume_modification_list

        out["volumes_modifications"] = (
            capo_ec2.types.volume_modification_list._deserialize_ec2_query(
                child_volumes_modifications
            )
        )
    return out
