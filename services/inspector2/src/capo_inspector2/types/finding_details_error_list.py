"""Generated from Smithy shape ``com.amazonaws.inspector2#FindingDetailsErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.finding_details_error

FindingDetailsErrorList: TypeAlias = list[
    "capo_inspector2.types.finding_details_error.FindingDetailsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingDetailsErrorList:
    import capo_inspector2.types.finding_details_error

    out: FindingDetailsErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.finding_details_error._deserialize_json(item))
    return out
