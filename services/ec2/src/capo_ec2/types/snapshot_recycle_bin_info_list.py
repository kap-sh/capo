"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotRecycleBinInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.snapshot_recycle_bin_info

SnapshotRecycleBinInfoList: TypeAlias = list[
    "capo_ec2.types.snapshot_recycle_bin_info.SnapshotRecycleBinInfo"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SnapshotRecycleBinInfoList:
    import capo_ec2.types.snapshot_recycle_bin_info

    out: SnapshotRecycleBinInfoList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.snapshot_recycle_bin_info._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> SnapshotRecycleBinInfoList:
    import capo_ec2.types.snapshot_recycle_bin_info

    out: SnapshotRecycleBinInfoList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.snapshot_recycle_bin_info._deserialize_ec2_query(child)
        )
    return out
