"""Generated from Smithy shape ``com.amazonaws.detective#AdministratorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.administrator

AdministratorList: TypeAlias = list["capo_detective.types.administrator.Administrator"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdministratorList:
    import capo_detective.types.administrator

    out: AdministratorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_detective.types.administrator._deserialize_json(item))
    return out
