"""Generated from Smithy shape ``com.amazonaws.codedeploy#InstanceStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_status

InstanceStatusList: TypeAlias = list[
    "capo_codedeploy.types.instance_status.InstanceStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceStatusList) -> list:
    import capo_codedeploy.types.instance_status

    out: list = []
    for item in value:
        out.append(capo_codedeploy.types.instance_status._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceStatusList) -> list:
    import capo_codedeploy.types.instance_status

    out: list = []
    for item in value:
        out.append(capo_codedeploy.types.instance_status._serialize_cbor(item))
    return out
