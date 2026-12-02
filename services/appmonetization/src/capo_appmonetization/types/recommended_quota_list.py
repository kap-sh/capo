"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedQuotaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.recommended_quota

RecommendedQuotaList: TypeAlias = list[
    "capo_appmonetization.types.recommended_quota.RecommendedQuota"
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendedQuotaList) -> list:
    import capo_appmonetization.types.recommended_quota

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.recommended_quota.serialize_json(item))
    return out


def deserialize_json(data: list) -> RecommendedQuotaList:
    import capo_appmonetization.types.recommended_quota

    out: RecommendedQuotaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.recommended_quota.deserialize_json(item))
    return out
