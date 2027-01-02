"""Generated from Smithy shape ``com.amazonaws.appflow#FilterOperatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.operator

FilterOperatorList: TypeAlias = list["capo_appflow.types.operator.Operator"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FilterOperatorList:
    import capo_appflow.types.operator

    out: FilterOperatorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.operator._deserialize_json(item))
    return out
