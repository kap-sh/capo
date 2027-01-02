"""Generated from Smithy shape ``com.amazonaws.rds#MetricList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.metric

MetricList: TypeAlias = list["capo_rds.types.metric.Metric"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MetricList:
    import capo_rds.types.metric

    out: MetricList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.metric._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> MetricList:
    import capo_rds.types.metric

    out: MetricList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.metric._deserialize_query(child))
    return out
