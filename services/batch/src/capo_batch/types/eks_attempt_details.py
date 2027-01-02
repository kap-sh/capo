"""Generated from Smithy shape ``com.amazonaws.batch#EksAttemptDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.eks_attempt_detail

EksAttemptDetails: TypeAlias = list[
    "capo_batch.types.eks_attempt_detail.EksAttemptDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EksAttemptDetails:
    import capo_batch.types.eks_attempt_detail

    out: EksAttemptDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.eks_attempt_detail._deserialize_json(item))
    return out
