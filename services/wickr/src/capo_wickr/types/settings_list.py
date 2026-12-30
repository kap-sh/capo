"""Generated from Smithy shape ``com.amazonaws.wickr#SettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.setting

SettingsList: TypeAlias = list["capo_wickr.types.setting.Setting"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SettingsList:
    import capo_wickr.types.setting

    out: SettingsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.setting.deserialize_json(item))
    return out
