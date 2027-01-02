"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#MetricTransformations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.metric_transformation

MetricTransformations: TypeAlias = list[
    "capo_cloudwatch_logs.types.metric_transformation.MetricTransformation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricTransformations) -> list:
    import capo_cloudwatch_logs.types.metric_transformation

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.metric_transformation._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> MetricTransformations:
    import capo_cloudwatch_logs.types.metric_transformation

    out: MetricTransformations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.metric_transformation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
