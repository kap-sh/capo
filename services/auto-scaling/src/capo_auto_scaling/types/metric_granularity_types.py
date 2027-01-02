"""Generated from Smithy shape ``com.amazonaws.autoscaling#MetricGranularityTypes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.metric_granularity_type

MetricGranularityTypes: TypeAlias = list[
    "capo_auto_scaling.types.metric_granularity_type.MetricGranularityType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MetricGranularityTypes:
    import capo_auto_scaling.types.metric_granularity_type

    out: MetricGranularityTypes = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.metric_granularity_type._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> MetricGranularityTypes:
    import capo_auto_scaling.types.metric_granularity_type

    out: MetricGranularityTypes = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.metric_granularity_type._deserialize_query(child)
        )
    return out
