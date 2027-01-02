"""Generated from Smithy shape ``com.amazonaws.sagemaker#NotebookInstanceAcceleratorTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.notebook_instance_accelerator_type

NotebookInstanceAcceleratorTypes: TypeAlias = list[
    "capo_sagemaker.types.notebook_instance_accelerator_type.NotebookInstanceAcceleratorType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotebookInstanceAcceleratorTypes) -> list:
    import capo_sagemaker.types.notebook_instance_accelerator_type

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.notebook_instance_accelerator_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> NotebookInstanceAcceleratorTypes:
    import capo_sagemaker.types.notebook_instance_accelerator_type

    out: NotebookInstanceAcceleratorTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.notebook_instance_accelerator_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
