"""Generated from Smithy shape ``com.amazonaws.elementalinference#GetOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.get_output

GetOutputList: TypeAlias = list["capo_elementalinference.types.get_output.GetOutput"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetOutputList:
    import capo_elementalinference.types.get_output

    out: GetOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elementalinference.types.get_output._deserialize_json(item))
    return out
