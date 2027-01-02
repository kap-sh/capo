"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedQuotaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.recommended_quota

RecommendedQuotaList: TypeAlias = list[
    "capo_appmonetization.types.recommended_quota.RecommendedQuota"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendedQuotaList:
    import capo_appmonetization.types.recommended_quota

    out: RecommendedQuotaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.recommended_quota._deserialize_json(item))
    return out
