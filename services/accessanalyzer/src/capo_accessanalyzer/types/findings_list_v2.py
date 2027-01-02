"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingsListV2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.finding_summary_v2

FindingsListV2: TypeAlias = list[
    "capo_accessanalyzer.types.finding_summary_v2.FindingSummaryV2"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingsListV2:
    import capo_accessanalyzer.types.finding_summary_v2

    out: FindingsListV2 = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.finding_summary_v2._deserialize_json(item))
    return out
