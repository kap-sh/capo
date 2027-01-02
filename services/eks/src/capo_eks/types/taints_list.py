"""Generated from Smithy shape ``com.amazonaws.eks#taintsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.taint

taintsList: TypeAlias = list["capo_eks.types.taint.Taint"]


# --- restJson1 ser/de ---
def _serialize_json(value: taintsList) -> list:
    import capo_eks.types.taint

    out: list = []
    for item in value:
        out.append(capo_eks.types.taint._serialize_json(item))
    return out


def _deserialize_json(data: list) -> taintsList:
    import capo_eks.types.taint

    out: taintsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.taint._deserialize_json(item))
    return out
