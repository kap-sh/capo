"""Generated from Smithy shape ``com.amazonaws.rds#MetricReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.metric_reference

MetricReferenceList: TypeAlias = list["capo_rds.types.metric_reference.MetricReference"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> MetricReferenceList:
    import capo_rds.types.metric_reference

    out: MetricReferenceList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.metric_reference.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> MetricReferenceList:
    import capo_rds.types.metric_reference

    out: MetricReferenceList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.metric_reference.deserialize_query(child))
    return out
