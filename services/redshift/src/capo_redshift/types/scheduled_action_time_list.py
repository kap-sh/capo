"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledActionTimeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.t_stamp

ScheduledActionTimeList: TypeAlias = list["capo_redshift.types.t_stamp.TStamp"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ScheduledActionTimeList:
    import capo_redshift.types.t_stamp

    out: ScheduledActionTimeList = []
    for child in el.findall("ScheduledActionTime"):
        out.append(capo_redshift.types.t_stamp._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ScheduledActionTimeList:
    import capo_redshift.types.t_stamp

    out: ScheduledActionTimeList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.t_stamp._deserialize_query(child))
    return out
