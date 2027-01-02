"""Generated from Smithy shape ``com.amazonaws.sagemaker#KernelSpecs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.kernel_spec

KernelSpecs: TypeAlias = list["capo_sagemaker.types.kernel_spec.KernelSpec"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KernelSpecs) -> list:
    import capo_sagemaker.types.kernel_spec

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.kernel_spec._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> KernelSpecs:
    import capo_sagemaker.types.kernel_spec

    out: KernelSpecs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.kernel_spec._deserialize_aws_json_1_1(item))
    return out
