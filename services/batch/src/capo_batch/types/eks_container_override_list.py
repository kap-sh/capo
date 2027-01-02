"""Generated from Smithy shape ``com.amazonaws.batch#EksContainerOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.eks_container_override

EksContainerOverrideList: TypeAlias = list[
    "capo_batch.types.eks_container_override.EksContainerOverride"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EksContainerOverrideList) -> list:
    import capo_batch.types.eks_container_override

    out: list = []
    for item in value:
        out.append(capo_batch.types.eks_container_override._serialize_json(item))
    return out
