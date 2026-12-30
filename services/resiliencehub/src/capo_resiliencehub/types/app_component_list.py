"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppComponentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.app_component

AppComponentList: TypeAlias = list[
    "capo_resiliencehub.types.app_component.AppComponent"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AppComponentList:
    import capo_resiliencehub.types.app_component

    out: AppComponentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.app_component.deserialize_json(item))
    return out
