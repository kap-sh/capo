"""Generated from Smithy shape ``com.amazonaws.resiliencehub#EksSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.eks_source

EksSourceList: TypeAlias = list["capo_resiliencehub.types.eks_source.EksSource"]


# --- restJson1 ser/de ---
def _serialize_json(value: EksSourceList) -> list:
    import capo_resiliencehub.types.eks_source

    out: list = []
    for item in value:
        out.append(capo_resiliencehub.types.eks_source._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EksSourceList:
    import capo_resiliencehub.types.eks_source

    out: EksSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.eks_source._deserialize_json(item))
    return out
