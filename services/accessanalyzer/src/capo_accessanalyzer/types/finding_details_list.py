"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.finding_details

FindingDetailsList: TypeAlias = list[
    "capo_accessanalyzer.types.finding_details.FindingDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingDetailsList:
    import capo_accessanalyzer.types.finding_details

    out: FindingDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.finding_details._deserialize_json(item))
    return out
