"""Generated from Smithy shape ``com.amazonaws.autoscaling#EnabledMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.enabled_metric

EnabledMetrics: TypeAlias = list["capo_auto_scaling.types.enabled_metric.EnabledMetric"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EnabledMetrics:
    import capo_auto_scaling.types.enabled_metric

    out: EnabledMetrics = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.enabled_metric._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> EnabledMetrics:
    import capo_auto_scaling.types.enabled_metric

    out: EnabledMetrics = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.enabled_metric._deserialize_query(child))
    return out
