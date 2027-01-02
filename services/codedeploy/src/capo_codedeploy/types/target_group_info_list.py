"""Generated from Smithy shape ``com.amazonaws.codedeploy#TargetGroupInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.target_group_info

TargetGroupInfoList: TypeAlias = list[
    "capo_codedeploy.types.target_group_info.TargetGroupInfo"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetGroupInfoList) -> list:
    import capo_codedeploy.types.target_group_info

    out: list = []
    for item in value:
        out.append(
            capo_codedeploy.types.target_group_info._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TargetGroupInfoList:
    import capo_codedeploy.types.target_group_info

    out: TargetGroupInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codedeploy.types.target_group_info._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetGroupInfoList) -> list:
    import capo_codedeploy.types.target_group_info

    out: list = []
    for item in value:
        out.append(capo_codedeploy.types.target_group_info._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> TargetGroupInfoList:
    import capo_codedeploy.types.target_group_info

    out: TargetGroupInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.target_group_info._deserialize_cbor(item))
    return out
