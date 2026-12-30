"""Generated from Smithy shape ``com.amazonaws.detective#InvestigationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.investigation_detail

InvestigationDetails: TypeAlias = list[
    "capo_detective.types.investigation_detail.InvestigationDetail"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> InvestigationDetails:
    import capo_detective.types.investigation_detail

    out: InvestigationDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_detective.types.investigation_detail.deserialize_json(item))
    return out
