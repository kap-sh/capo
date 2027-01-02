"""Generated from Smithy shape ``com.amazonaws.vpclattice#TargetFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.target_failure

TargetFailureList: TypeAlias = list[
    "capo_vpc_lattice.types.target_failure.TargetFailure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetFailureList:
    import capo_vpc_lattice.types.target_failure

    out: TargetFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_vpc_lattice.types.target_failure._deserialize_json(item))
    return out
