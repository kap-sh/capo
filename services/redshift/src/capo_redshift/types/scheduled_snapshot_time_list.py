"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledSnapshotTimeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.t_stamp

ScheduledSnapshotTimeList: TypeAlias = list["capo_redshift.types.t_stamp.TStamp"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ScheduledSnapshotTimeList:
    import capo_redshift.types.t_stamp

    out: ScheduledSnapshotTimeList = []
    for child in el.findall("SnapshotTime"):
        out.append(capo_redshift.types.t_stamp._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ScheduledSnapshotTimeList:
    import capo_redshift.types.t_stamp

    out: ScheduledSnapshotTimeList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.t_stamp._deserialize_query(child))
    return out
