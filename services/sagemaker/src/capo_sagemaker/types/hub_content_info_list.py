"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubContentInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_content_info

HubContentInfoList: TypeAlias = list[
    "capo_sagemaker.types.hub_content_info.HubContentInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HubContentInfoList:
    import capo_sagemaker.types.hub_content_info

    out: HubContentInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.hub_content_info._deserialize_aws_json_1_1(item)
        )
    return out
