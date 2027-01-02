"""Generated from Smithy shape ``com.amazonaws.ec2#LockedSnapshotsInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.locked_snapshots_info

LockedSnapshotsInfoList: TypeAlias = list[
    "capo_ec2.types.locked_snapshots_info.LockedSnapshotsInfo"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LockedSnapshotsInfoList:
    import capo_ec2.types.locked_snapshots_info

    out: LockedSnapshotsInfoList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.locked_snapshots_info._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> LockedSnapshotsInfoList:
    import capo_ec2.types.locked_snapshots_info

    out: LockedSnapshotsInfoList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.locked_snapshots_info._deserialize_ec2_query(child))
    return out
