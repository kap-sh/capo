"""Generated from Smithy shape ``com.amazonaws.eks#UpdateParams``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.update_param

UpdateParams: TypeAlias = list["capo_eks.types.update_param.UpdateParam"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpdateParams:
    import capo_eks.types.update_param

    out: UpdateParams = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.update_param._deserialize_json(item))
    return out
