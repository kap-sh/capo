"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.app

AppList: TypeAlias = list["capo_appmonetization.types.app.App"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppList:
    import capo_appmonetization.types.app

    out: AppList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.app._deserialize_json(item))
    return out
