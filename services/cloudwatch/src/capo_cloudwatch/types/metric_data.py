"""Generated from Smithy shape ``com.amazonaws.cloudwatch#MetricData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.metric_datum

MetricData: TypeAlias = list["capo_cloudwatch.types.metric_datum.MetricDatum"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MetricData) -> list:
    import capo_cloudwatch.types.metric_datum

    out: list = []
    for item in value:
        out.append(capo_cloudwatch.types.metric_datum._serialize_aws_json_1_0(item))
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: MetricData, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.metric_datum

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.metric_datum._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: MetricData, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.metric_datum

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.metric_datum._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MetricData) -> list:
    import capo_cloudwatch.types.metric_datum

    out: list = []
    for item in value:
        out.append(capo_cloudwatch.types.metric_datum._serialize_cbor(item))
    return out
