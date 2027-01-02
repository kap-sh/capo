"""Generated from Smithy shape ``com.amazonaws.outposts#OrderingRequirementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.ordering_requirement

OrderingRequirementList: TypeAlias = list[
    "capo_outposts.types.ordering_requirement.OrderingRequirement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OrderingRequirementList:
    import capo_outposts.types.ordering_requirement

    out: OrderingRequirementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.ordering_requirement._deserialize_json(item))
    return out
