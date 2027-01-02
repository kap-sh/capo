"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.finding_source

FindingSourceList: TypeAlias = list[
    "capo_accessanalyzer.types.finding_source.FindingSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingSourceList:
    import capo_accessanalyzer.types.finding_source

    out: FindingSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.finding_source._deserialize_json(item))
    return out
