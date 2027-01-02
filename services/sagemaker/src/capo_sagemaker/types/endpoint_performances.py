"""Generated from Smithy shape ``com.amazonaws.sagemaker#EndpointPerformances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_performance

EndpointPerformances: TypeAlias = list[
    "capo_sagemaker.types.endpoint_performance.EndpointPerformance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EndpointPerformances:
    import capo_sagemaker.types.endpoint_performance

    out: EndpointPerformances = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.endpoint_performance._deserialize_aws_json_1_1(item)
        )
    return out
