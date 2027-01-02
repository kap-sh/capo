"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubContentDependencyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_content_dependency

HubContentDependencyList: TypeAlias = list[
    "capo_sagemaker.types.hub_content_dependency.HubContentDependency"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HubContentDependencyList:
    import capo_sagemaker.types.hub_content_dependency

    out: HubContentDependencyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.hub_content_dependency._deserialize_aws_json_1_1(item)
        )
    return out
