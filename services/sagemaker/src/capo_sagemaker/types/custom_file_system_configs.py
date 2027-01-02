"""Generated from Smithy shape ``com.amazonaws.sagemaker#CustomFileSystemConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.custom_file_system_config

CustomFileSystemConfigs: TypeAlias = list[
    "capo_sagemaker.types.custom_file_system_config.CustomFileSystemConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomFileSystemConfigs) -> list:
    import capo_sagemaker.types.custom_file_system_config

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.custom_file_system_config._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> CustomFileSystemConfigs:
    import capo_sagemaker.types.custom_file_system_config

    out: CustomFileSystemConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.custom_file_system_config._deserialize_aws_json_1_1(
                item
            )
        )
    return out
