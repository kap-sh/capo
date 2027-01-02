"""Generated from Smithy shape ``com.amazonaws.cloudwatch#MetricStreamStatisticsAdditionalStatistics``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.metric_stream_statistic

MetricStreamStatisticsAdditionalStatistics: TypeAlias = list[
    "capo_cloudwatch.types.metric_stream_statistic.MetricStreamStatistic"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MetricStreamStatisticsAdditionalStatistics) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> MetricStreamStatisticsAdditionalStatistics:
    return [item for item in data if item is not None]


# --- awsQuery ser/de ---
def _serialize_query(
    value: MetricStreamStatisticsAdditionalStatistics,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> MetricStreamStatisticsAdditionalStatistics:
    out: MetricStreamStatisticsAdditionalStatistics = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: MetricStreamStatisticsAdditionalStatistics,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(
    parent: Element, tag: str
) -> MetricStreamStatisticsAdditionalStatistics:
    out: MetricStreamStatisticsAdditionalStatistics = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MetricStreamStatisticsAdditionalStatistics) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> MetricStreamStatisticsAdditionalStatistics:
    return [item for item in data if item is not None]
