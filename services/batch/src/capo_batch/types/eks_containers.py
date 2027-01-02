"""Generated from Smithy shape ``com.amazonaws.batch#EksContainers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.eks_container

EksContainers: TypeAlias = list["capo_batch.types.eks_container.EksContainer"]


# --- restJson1 ser/de ---
def _serialize_json(value: EksContainers) -> list:
    import capo_batch.types.eks_container

    out: list = []
    for item in value:
        out.append(capo_batch.types.eks_container._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EksContainers:
    import capo_batch.types.eks_container

    out: EksContainers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.eks_container._deserialize_json(item))
    return out
