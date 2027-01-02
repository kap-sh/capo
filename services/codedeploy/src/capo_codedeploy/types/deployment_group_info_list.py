"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentGroupInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_group_info

DeploymentGroupInfoList: TypeAlias = list[
    "capo_codedeploy.types.deployment_group_info.DeploymentGroupInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeploymentGroupInfoList:
    import capo_codedeploy.types.deployment_group_info

    out: DeploymentGroupInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codedeploy.types.deployment_group_info._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DeploymentGroupInfoList:
    import capo_codedeploy.types.deployment_group_info

    out: DeploymentGroupInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.deployment_group_info._deserialize_cbor(item))
    return out
