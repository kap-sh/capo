"""Generated from Smithy shape ``com.amazonaws.codepipeline#DeployTargetEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.deploy_target_event

DeployTargetEventList: TypeAlias = list[
    "capo_codepipeline.types.deploy_target_event.DeployTargetEvent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeployTargetEventList:
    import capo_codepipeline.types.deploy_target_event

    out: DeployTargetEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.deploy_target_event._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DeployTargetEventList:
    import capo_codepipeline.types.deploy_target_event

    out: DeployTargetEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.deploy_target_event._deserialize_cbor(item))
    return out
