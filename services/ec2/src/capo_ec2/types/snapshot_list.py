"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.snapshot

SnapshotList: TypeAlias = list["capo_ec2.types.snapshot.Snapshot"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SnapshotList:
    import capo_ec2.types.snapshot

    out: SnapshotList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.snapshot._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SnapshotList:
    import capo_ec2.types.snapshot

    out: SnapshotList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.snapshot._deserialize_ec2_query(child))
    return out
