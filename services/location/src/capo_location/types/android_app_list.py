"""Generated from Smithy shape ``com.amazonaws.location#AndroidAppList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.android_app

AndroidAppList: TypeAlias = list["capo_location.types.android_app.AndroidApp"]


# --- restJson1 ser/de ---
def _serialize_json(value: AndroidAppList) -> list:
    import capo_location.types.android_app

    out: list = []
    for item in value:
        out.append(capo_location.types.android_app._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AndroidAppList:
    import capo_location.types.android_app

    out: AndroidAppList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.android_app._deserialize_json(item))
    return out
