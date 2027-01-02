"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppInputSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.app_input_source

AppInputSourceList: TypeAlias = list[
    "capo_resiliencehub.types.app_input_source.AppInputSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppInputSourceList:
    import capo_resiliencehub.types.app_input_source

    out: AppInputSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.app_input_source._deserialize_json(item))
    return out
