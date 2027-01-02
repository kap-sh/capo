"""Generated from Smithy shape ``com.amazonaws.batch#EksContainerDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.eks_container_detail

EksContainerDetails: TypeAlias = list[
    "capo_batch.types.eks_container_detail.EksContainerDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EksContainerDetails:
    import capo_batch.types.eks_container_detail

    out: EksContainerDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.eks_container_detail._deserialize_json(item))
    return out
