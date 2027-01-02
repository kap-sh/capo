"""Generated from Smithy shape ``com.amazonaws.autoscaling#PredictiveScalingForecastTimestamps``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.timestamp_type

PredictiveScalingForecastTimestamps: TypeAlias = list[
    "capo_auto_scaling.types.timestamp_type.TimestampType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PredictiveScalingForecastTimestamps:
    import capo_auto_scaling.types.timestamp_type

    out: PredictiveScalingForecastTimestamps = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.timestamp_type._deserialize_query(child))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> PredictiveScalingForecastTimestamps:
    import capo_auto_scaling.types.timestamp_type

    out: PredictiveScalingForecastTimestamps = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.timestamp_type._deserialize_query(child))
    return out
