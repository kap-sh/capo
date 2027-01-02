"""Generated from Smithy shape ``com.amazonaws.autoscaling#MetricCollectionTypes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.metric_collection_type

MetricCollectionTypes: TypeAlias = list[
    "capo_auto_scaling.types.metric_collection_type.MetricCollectionType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MetricCollectionTypes:
    import capo_auto_scaling.types.metric_collection_type

    out: MetricCollectionTypes = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.metric_collection_type._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> MetricCollectionTypes:
    import capo_auto_scaling.types.metric_collection_type

    out: MetricCollectionTypes = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.metric_collection_type._deserialize_query(child)
        )
    return out
