"""Generated from Smithy shape ``com.amazonaws.autoscaling#MetricType``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

MetricType: TypeAlias = Literal[
    "ASGAverageCPUUtilization",
    "ASGAverageCPUUtilizationHighResolution",
    "ASGAverageNetworkIn",
    "ASGAverageNetworkOut",
    "ALBRequestCountPerTarget",
]


# --- awsQuery ser/de ---
def _to_query_text(value: MetricType) -> str:
    return value


def _from_query_text(text: str) -> MetricType:
    return cast(MetricType, text)


def _serialize_query(
    value: MetricType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> MetricType:
    return _from_query_text(el.text or "")
