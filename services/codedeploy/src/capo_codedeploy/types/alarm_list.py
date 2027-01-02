"""Generated from Smithy shape ``com.amazonaws.codedeploy#AlarmList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.alarm

AlarmList: TypeAlias = list["capo_codedeploy.types.alarm.Alarm"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AlarmList) -> list:
    import capo_codedeploy.types.alarm

    out: list = []
    for item in value:
        out.append(capo_codedeploy.types.alarm._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> AlarmList:
    import capo_codedeploy.types.alarm

    out: AlarmList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.alarm._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlarmList) -> list:
    import capo_codedeploy.types.alarm

    out: list = []
    for item in value:
        out.append(capo_codedeploy.types.alarm._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> AlarmList:
    import capo_codedeploy.types.alarm

    out: AlarmList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.alarm._deserialize_cbor(item))
    return out
