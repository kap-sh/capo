"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelDashboardEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_dashboard_endpoint

ModelDashboardEndpoints: TypeAlias = list[
    "capo_sagemaker.types.model_dashboard_endpoint.ModelDashboardEndpoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelDashboardEndpoints:
    import capo_sagemaker.types.model_dashboard_endpoint

    out: ModelDashboardEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_dashboard_endpoint._deserialize_aws_json_1_1(
                item
            )
        )
    return out
