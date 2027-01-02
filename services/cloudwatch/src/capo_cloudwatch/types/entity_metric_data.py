"""Generated from Smithy shape ``com.amazonaws.cloudwatch#EntityMetricData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.entity
    import capo_cloudwatch.types.metric_data


class EntityMetricData(TypedDict, closed=True):
    entity: NotRequired["capo_cloudwatch.types.entity.Entity"]
    """<p>The entity associated with the metrics.</p>"""
    metric_data: NotRequired["capo_cloudwatch.types.metric_data.MetricData"]
    """<p>The metric data.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EntityMetricData) -> dict:
    out: dict = {}
    if "entity" in value:
        import capo_cloudwatch.types.entity

        out["Entity"] = capo_cloudwatch.types.entity._serialize_aws_json_1_0(
            value["entity"]
        )
    if "metric_data" in value:
        import capo_cloudwatch.types.metric_data

        out["MetricData"] = capo_cloudwatch.types.metric_data._serialize_aws_json_1_0(
            value["metric_data"]
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: EntityMetricData, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "entity" in value:
        import capo_cloudwatch.types.entity

        capo_cloudwatch.types.entity._serialize_query(
            value["entity"], pairs, f"{key_prefix}Entity"
        )
    if "metric_data" in value:
        import capo_cloudwatch.types.metric_data

        capo_cloudwatch.types.metric_data._serialize_query(
            value["metric_data"], pairs, f"{key_prefix}MetricData"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EntityMetricData) -> dict:
    out: dict = {}
    if "entity" in value:
        import capo_cloudwatch.types.entity

        out["Entity"] = capo_cloudwatch.types.entity._serialize_cbor(value["entity"])
    if "metric_data" in value:
        import capo_cloudwatch.types.metric_data

        out["MetricData"] = capo_cloudwatch.types.metric_data._serialize_cbor(
            value["metric_data"]
        )
    return out
