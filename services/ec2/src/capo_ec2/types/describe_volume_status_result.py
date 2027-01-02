"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVolumeStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.volume_status_list


class DescribeVolumeStatusResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    volume_statuses: NotRequired["capo_ec2.types.volume_status_list.VolumeStatusList"]
    """<p>Information about the status of the volumes.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVolumeStatusResult:
    out: DescribeVolumeStatusResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_volume_statuses = el.find("volumeStatusSet")
    if child_volume_statuses is not None:
        import capo_ec2.types.volume_status_list

        out["volume_statuses"] = (
            capo_ec2.types.volume_status_list._deserialize_ec2_query(
                child_volume_statuses
            )
        )
    return out
