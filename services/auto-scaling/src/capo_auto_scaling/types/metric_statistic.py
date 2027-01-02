"""Generated from Smithy shape ``com.amazonaws.autoscaling#MetricStatistic``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

MetricStatistic: TypeAlias = Literal[
    "Average",
    "Minimum",
    "Maximum",
    "SampleCount",
    "Sum",
]


# --- awsQuery ser/de ---
def _to_query_text(value: MetricStatistic) -> str:
    return value


def _from_query_text(text: str) -> MetricStatistic:
    return cast(MetricStatistic, text)


def _serialize_query(
    value: MetricStatistic, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> MetricStatistic:
    return _from_query_text(el.text or "")
