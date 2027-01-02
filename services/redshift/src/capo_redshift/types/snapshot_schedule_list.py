"""Generated from Smithy shape ``com.amazonaws.redshift#SnapshotScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.snapshot_schedule

SnapshotScheduleList: TypeAlias = list[
    "capo_redshift.types.snapshot_schedule.SnapshotSchedule"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SnapshotScheduleList:
    import capo_redshift.types.snapshot_schedule

    out: SnapshotScheduleList = []
    for child in el.findall("SnapshotSchedule"):
        out.append(capo_redshift.types.snapshot_schedule._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SnapshotScheduleList:
    import capo_redshift.types.snapshot_schedule

    out: SnapshotScheduleList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.snapshot_schedule._deserialize_query(child))
    return out
