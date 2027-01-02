"""Generated from Smithy shape ``com.amazonaws.autoscaling#PredefinedLoadMetricType``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

PredefinedLoadMetricType: TypeAlias = Literal[
    "ASGTotalCPUUtilization",
    "ASGTotalNetworkIn",
    "ASGTotalNetworkOut",
    "ALBTargetGroupRequestCount",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PredefinedLoadMetricType) -> str:
    return value


def _from_query_text(text: str) -> PredefinedLoadMetricType:
    return cast(PredefinedLoadMetricType, text)


def _serialize_query(
    value: PredefinedLoadMetricType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PredefinedLoadMetricType:
    return _from_query_text(el.text or "")
