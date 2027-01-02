"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentsInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_info

DeploymentsInfoList: TypeAlias = list[
    "capo_codedeploy.types.deployment_info.DeploymentInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeploymentsInfoList:
    import capo_codedeploy.types.deployment_info

    out: DeploymentsInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codedeploy.types.deployment_info._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DeploymentsInfoList:
    import capo_codedeploy.types.deployment_info

    out: DeploymentsInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.deployment_info._deserialize_cbor(item))
    return out
