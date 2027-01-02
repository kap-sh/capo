"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ApiKeySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_summary

ApiKeySummaryList: TypeAlias = list[
    "capo_amplifygen3.types.api_key_summary.ApiKeySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiKeySummaryList:
    import capo_amplifygen3.types.api_key_summary

    out: ApiKeySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.api_key_summary._deserialize_json(item))
    return out
