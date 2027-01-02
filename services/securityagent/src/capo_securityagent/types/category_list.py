"""Generated from Smithy shape ``com.amazonaws.securityagent#CategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.category

CategoryList: TypeAlias = list["capo_securityagent.types.category.Category"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CategoryList:
    import capo_securityagent.types.category

    out: CategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.category._deserialize_json(item))
    return out
