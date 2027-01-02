"""Generated from Smithy shape ``com.amazonaws.ec2#CopySnapshotResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class CopySnapshotResult(TypedDict, closed=True):
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags applied to the new snapshot.</p>"""
    snapshot_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the new snapshot.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CopySnapshotResult:
    out: CopySnapshotResult = {}  # type: ignore[typeddict-item]
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_snapshot_id = el.find("snapshotId")
    if child_snapshot_id is not None:
        out["snapshot_id"] = str(child_snapshot_id.text or "")
    return out
