"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_limit

AppLimitList: TypeAlias = list["capo_amplifygen3.types.app_limit.AppLimit"]


# --- restJson1 ser/de ---
def serialize_json(value: AppLimitList) -> list:
    import capo_amplifygen3.types.app_limit

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.app_limit.serialize_json(item))
    return out


def deserialize_json(data: list) -> AppLimitList:
    import capo_amplifygen3.types.app_limit

    out: AppLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.app_limit.deserialize_json(item))
    return out
