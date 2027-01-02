"""Generated from Smithy shape ``com.amazonaws.autoscaling#PredefinedMetricPairType``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

PredefinedMetricPairType: TypeAlias = Literal[
    "ASGCPUUtilization",
    "ASGNetworkIn",
    "ASGNetworkOut",
    "ALBRequestCount",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PredefinedMetricPairType) -> str:
    return value


def _from_query_text(text: str) -> PredefinedMetricPairType:
    return cast(PredefinedMetricPairType, text)


def _serialize_query(
    value: PredefinedMetricPairType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PredefinedMetricPairType:
    return _from_query_text(el.text or "")
