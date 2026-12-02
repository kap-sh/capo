"""Generated from Smithy shape ``com.amazonaws.cloudextensions#SettingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.setting

SettingList: TypeAlias = list["capo_cloudextensions.types.setting.Setting"]


# --- restJson1 ser/de ---
def serialize_json(value: SettingList) -> list:
    import capo_cloudextensions.types.setting

    out: list = []
    for item in value:
        out.append(capo_cloudextensions.types.setting.serialize_json(item))
    return out


def deserialize_json(data: list) -> SettingList:
    import capo_cloudextensions.types.setting

    out: SettingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudextensions.types.setting.deserialize_json(item))
    return out
