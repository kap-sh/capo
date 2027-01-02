"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.snapshot_info

SnapshotSet: TypeAlias = list["capo_ec2.types.snapshot_info.SnapshotInfo"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SnapshotSet:
    import capo_ec2.types.snapshot_info

    out: SnapshotSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.snapshot_info._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SnapshotSet:
    import capo_ec2.types.snapshot_info

    out: SnapshotSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.snapshot_info._deserialize_ec2_query(child))
    return out
