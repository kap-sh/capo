"""Generated from Smithy shape ``com.amazonaws.sagemaker#StatusDetailsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.scheduler_config_component
    import capo_sagemaker.types.scheduler_resource_status

StatusDetailsMap: TypeAlias = dict[
    "capo_sagemaker.types.scheduler_config_component.SchedulerConfigComponent",
    "capo_sagemaker.types.scheduler_resource_status.SchedulerResourceStatus",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StatusDetailsMap:
    out: StatusDetailsMap = {}
    for key, value in data.items():
        import capo_sagemaker.types.scheduler_config_component

        if value is None:
            continue
        import capo_sagemaker.types.scheduler_resource_status

        out[
            capo_sagemaker.types.scheduler_config_component._deserialize_aws_json_1_1(
                key
            )
        ] = capo_sagemaker.types.scheduler_resource_status._deserialize_aws_json_1_1(
            value
        )
    return out
