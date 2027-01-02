"""Generated from Smithy shape ``com.amazonaws.appstream#AgentAccessSettingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.agent_access_setting

AgentAccessSettingList: TypeAlias = list[
    "capo_appstream.types.agent_access_setting.AgentAccessSetting"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgentAccessSettingList) -> list:
    import capo_appstream.types.agent_access_setting

    out: list = []
    for item in value:
        out.append(
            capo_appstream.types.agent_access_setting._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AgentAccessSettingList:
    import capo_appstream.types.agent_access_setting

    out: AgentAccessSettingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.agent_access_setting._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentAccessSettingList) -> list:
    import capo_appstream.types.agent_access_setting

    out: list = []
    for item in value:
        out.append(capo_appstream.types.agent_access_setting._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> AgentAccessSettingList:
    import capo_appstream.types.agent_access_setting

    out: AgentAccessSettingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.agent_access_setting._deserialize_cbor(item))
    return out
