"""Generated from Smithy shape ``com.amazonaws.autoscaling#TargetTrackingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.customized_metric_specification
    import capo_auto_scaling.types.disable_scale_in
    import capo_auto_scaling.types.metric_scale
    import capo_auto_scaling.types.predefined_metric_specification


class TargetTrackingConfiguration(TypedDict, closed=True):
    predefined_metric_specification: NotRequired[
        "capo_auto_scaling.types.predefined_metric_specification.PredefinedMetricSpecification"
    ]
    """<p>A predefined metric. You must specify either a predefined metric or a customized metric.</p>"""
    customized_metric_specification: NotRequired[
        "capo_auto_scaling.types.customized_metric_specification.CustomizedMetricSpecification"
    ]
    """<p>A customized metric. You must specify either a predefined metric or a customized metric.</p>"""
    target_value: NotRequired["capo_auto_scaling.types.metric_scale.MetricScale"]
    """<p>The target value for the metric.</p> <note> <p>Some metrics are based on a count instead of a percentage, such as the request count for an Application Load Balancer or the number of messages in an SQS queue. If the scaling policy specifies one of these metrics, specify the target utilization as the optimal average request or message count per instance during any one-minute interval. </p> </note>"""
    disable_scale_in: NotRequired[
        "capo_auto_scaling.types.disable_scale_in.DisableScaleIn"
    ]
    """<p>Indicates whether scaling in by the target tracking scaling policy is disabled. If scaling in is disabled, the target tracking scaling policy doesn't remove instances from the Auto Scaling group. Otherwise, the target tracking scaling policy can remove instances from the Auto Scaling group. The default is <code>false</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TargetTrackingConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "predefined_metric_specification" in value:
        import capo_auto_scaling.types.predefined_metric_specification

        capo_auto_scaling.types.predefined_metric_specification._serialize_query(
            value["predefined_metric_specification"],
            pairs,
            f"{key_prefix}PredefinedMetricSpecification",
        )
    if "customized_metric_specification" in value:
        import capo_auto_scaling.types.customized_metric_specification

        capo_auto_scaling.types.customized_metric_specification._serialize_query(
            value["customized_metric_specification"],
            pairs,
            f"{key_prefix}CustomizedMetricSpecification",
        )
    if "target_value" in value:
        pairs.append(
            (
                f"{key_prefix}TargetValue",
                (
                    "NaN"
                    if value["target_value"] != value["target_value"]
                    else "Infinity"
                    if value["target_value"] == float("inf")
                    else "-Infinity"
                    if value["target_value"] == float("-inf")
                    else str(value["target_value"])
                ),
            )
        )
    if "disable_scale_in" in value:
        pairs.append(
            (
                f"{key_prefix}DisableScaleIn",
                "true" if value["disable_scale_in"] else "false",
            )
        )


def _deserialize_query(el: Element) -> TargetTrackingConfiguration:
    out: TargetTrackingConfiguration = {}  # type: ignore[typeddict-item]
    child_predefined_metric_specification = el.find("PredefinedMetricSpecification")
    if child_predefined_metric_specification is not None:
        import capo_auto_scaling.types.predefined_metric_specification

        out["predefined_metric_specification"] = (
            capo_auto_scaling.types.predefined_metric_specification._deserialize_query(
                child_predefined_metric_specification
            )
        )
    child_customized_metric_specification = el.find("CustomizedMetricSpecification")
    if child_customized_metric_specification is not None:
        import capo_auto_scaling.types.customized_metric_specification

        out["customized_metric_specification"] = (
            capo_auto_scaling.types.customized_metric_specification._deserialize_query(
                child_customized_metric_specification
            )
        )
    child_target_value = el.find("TargetValue")
    if child_target_value is not None:
        out["target_value"] = float(child_target_value.text or "")
    child_disable_scale_in = el.find("DisableScaleIn")
    if child_disable_scale_in is not None:
        out["disable_scale_in"] = (child_disable_scale_in.text or "").lower() == "true"
    return out
