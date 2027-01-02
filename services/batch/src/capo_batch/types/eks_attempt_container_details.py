"""Generated from Smithy shape ``com.amazonaws.batch#EksAttemptContainerDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.eks_attempt_container_detail

EksAttemptContainerDetails: TypeAlias = list[
    "capo_batch.types.eks_attempt_container_detail.EksAttemptContainerDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EksAttemptContainerDetails:
    import capo_batch.types.eks_attempt_container_detail

    out: EksAttemptContainerDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.eks_attempt_container_detail._deserialize_json(item)
        )
    return out
