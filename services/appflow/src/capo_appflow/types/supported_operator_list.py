"""Generated from Smithy shape ``com.amazonaws.appflow#SupportedOperatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.operators

SupportedOperatorList: TypeAlias = list["capo_appflow.types.operators.Operators"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SupportedOperatorList:
    import capo_appflow.types.operators

    out: SupportedOperatorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.operators._deserialize_json(item))
    return out
