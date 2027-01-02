"""Generated from Smithy shape ``com.amazonaws.batch#EksVolumes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.eks_volume

EksVolumes: TypeAlias = list["capo_batch.types.eks_volume.EksVolume"]


# --- restJson1 ser/de ---
def _serialize_json(value: EksVolumes) -> list:
    import capo_batch.types.eks_volume

    out: list = []
    for item in value:
        out.append(capo_batch.types.eks_volume._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EksVolumes:
    import capo_batch.types.eks_volume

    out: EksVolumes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.eks_volume._deserialize_json(item))
    return out
