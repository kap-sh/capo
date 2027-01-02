"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#PathElementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.path_element

PathElementList: TypeAlias = list["capo_accessanalyzer.types.path_element.PathElement"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PathElementList:
    import capo_accessanalyzer.types.path_element

    out: PathElementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.path_element._deserialize_json(item))
    return out
