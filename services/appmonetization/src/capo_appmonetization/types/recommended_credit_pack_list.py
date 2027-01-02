"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedCreditPackList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.recommended_credit_pack

RecommendedCreditPackList: TypeAlias = list[
    "capo_appmonetization.types.recommended_credit_pack.RecommendedCreditPack"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendedCreditPackList:
    import capo_appmonetization.types.recommended_credit_pack

    out: RecommendedCreditPackList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.recommended_credit_pack._deserialize_json(item)
        )
    return out
