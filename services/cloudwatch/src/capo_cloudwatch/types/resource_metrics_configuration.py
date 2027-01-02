"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ResourceMetricsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.resource_arn
    import capo_cloudwatch.types.resource_metric_selection_list
    import capo_cloudwatch.types.timestamp


class ResourceMetricsConfiguration(TypedDict, closed=True):
    resource_arn: NotRequired["capo_cloudwatch.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services resource that this configuration applies to.</p>"""
    created_at: NotRequired["capo_cloudwatch.types.timestamp.Timestamp"]
    """<p>The date and time that the resource metrics configuration was created.</p>"""
    updated_at: NotRequired["capo_cloudwatch.types.timestamp.Timestamp"]
    """<p>The date and time that the resource metrics configuration was last updated. When the configuration is first created, this value is the same as <code>CreatedAt</code>.</p>"""
    metric_selections: NotRequired[
        "capo_cloudwatch.types.resource_metric_selection_list.ResourceMetricSelectionList"
    ]
    """<p>The metrics that Amazon CloudWatch collects for the resource. If this field is not present, Amazon CloudWatch collects all available detailed metrics for the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ResourceMetricsConfiguration:
    out: ResourceMetricsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("CreatedAt") is not None:
        import capo_cloudwatch.types.timestamp

        out["created_at"] = capo_cloudwatch.types.timestamp._deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_cloudwatch.types.timestamp

        out["updated_at"] = capo_cloudwatch.types.timestamp._deserialize_aws_json_1_0(
            data["UpdatedAt"]
        )
    if data.get("MetricSelections") is not None:
        import capo_cloudwatch.types.resource_metric_selection_list

        out["metric_selections"] = (
            capo_cloudwatch.types.resource_metric_selection_list._deserialize_aws_json_1_0(
                data["MetricSelections"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceMetricsConfiguration:
    out: ResourceMetricsConfiguration = {}  # type: ignore[typeddict-item]
    child_resource_arn = el.find("ResourceArn")
    if child_resource_arn is not None:
        out["resource_arn"] = str(child_resource_arn.text or "")
    child_created_at = el.find("CreatedAt")
    if child_created_at is not None:
        import capo_cloudwatch.types.timestamp

        out["created_at"] = capo_cloudwatch.types.timestamp._deserialize_query(
            child_created_at
        )
    child_updated_at = el.find("UpdatedAt")
    if child_updated_at is not None:
        import capo_cloudwatch.types.timestamp

        out["updated_at"] = capo_cloudwatch.types.timestamp._deserialize_query(
            child_updated_at
        )
    child_metric_selections = el.find("MetricSelections")
    if child_metric_selections is not None:
        import capo_cloudwatch.types.resource_metric_selection_list

        out["metric_selections"] = (
            capo_cloudwatch.types.resource_metric_selection_list._deserialize_query(
                child_metric_selections
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResourceMetricsConfiguration:
    out: ResourceMetricsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("CreatedAt") is not None:
        import capo_cloudwatch.types.timestamp

        out["created_at"] = capo_cloudwatch.types.timestamp._deserialize_cbor(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_cloudwatch.types.timestamp

        out["updated_at"] = capo_cloudwatch.types.timestamp._deserialize_cbor(
            data["UpdatedAt"]
        )
    if data.get("MetricSelections") is not None:
        import capo_cloudwatch.types.resource_metric_selection_list

        out["metric_selections"] = (
            capo_cloudwatch.types.resource_metric_selection_list._deserialize_cbor(
                data["MetricSelections"]
            )
        )
    return out
