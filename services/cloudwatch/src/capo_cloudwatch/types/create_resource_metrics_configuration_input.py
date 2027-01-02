"""Generated from Smithy shape ``com.amazonaws.cloudwatch#CreateResourceMetricsConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.resource_arn
    import capo_cloudwatch.types.resource_metric_selection_list


class CreateResourceMetricsConfigurationInput(TypedDict, closed=True):
    resource_arn: NotRequired["capo_cloudwatch.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services resource to enable detailed monitoring for.</p>"""
    metric_selections: NotRequired[
        "capo_cloudwatch.types.resource_metric_selection_list.ResourceMetricSelectionList"
    ]
    """<p>Specifies which metrics Amazon CloudWatch collects for the resource. If you omit this parameter, Amazon CloudWatch collects all available detailed metrics for the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateResourceMetricsConfigurationInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    if "metric_selections" in value:
        import capo_cloudwatch.types.resource_metric_selection_list

        out["MetricSelections"] = (
            capo_cloudwatch.types.resource_metric_selection_list._serialize_aws_json_1_0(
                value["metric_selections"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateResourceMetricsConfigurationInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
    if "metric_selections" in value:
        import capo_cloudwatch.types.resource_metric_selection_list

        capo_cloudwatch.types.resource_metric_selection_list._serialize_query(
            value["metric_selections"], pairs, f"{key_prefix}MetricSelections"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateResourceMetricsConfigurationInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    if "metric_selections" in value:
        import capo_cloudwatch.types.resource_metric_selection_list

        out["MetricSelections"] = (
            capo_cloudwatch.types.resource_metric_selection_list._serialize_cbor(
                value["metric_selections"]
            )
        )
    return out
