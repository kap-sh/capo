"""Generated from Smithy shape ``com.amazonaws.appconfig#ApplicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.application

ApplicationList: TypeAlias = list["capo_appconfig.types.application.Application"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationList:
    import capo_appconfig.types.application

    out: ApplicationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.application._deserialize_json(item))
    return out
