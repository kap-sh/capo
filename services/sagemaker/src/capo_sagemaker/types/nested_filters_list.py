"""Generated from Smithy shape ``com.amazonaws.sagemaker#NestedFiltersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.nested_filters

NestedFiltersList: TypeAlias = list["capo_sagemaker.types.nested_filters.NestedFilters"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NestedFiltersList) -> list:
    import capo_sagemaker.types.nested_filters

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.nested_filters._serialize_aws_json_1_1(item))
    return out
