"""Generated from Smithy shape ``com.amazonaws.autoscaling#PredefinedScalingMetricType``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

PredefinedScalingMetricType: TypeAlias = Literal[
    "ASGAverageCPUUtilization",
    "ASGAverageNetworkIn",
    "ASGAverageNetworkOut",
    "ALBRequestCountPerTarget",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PredefinedScalingMetricType) -> str:
    return value


def _from_query_text(text: str) -> PredefinedScalingMetricType:
    return cast(PredefinedScalingMetricType, text)


def _serialize_query(
    value: PredefinedScalingMetricType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PredefinedScalingMetricType:
    return _from_query_text(el.text or "")
