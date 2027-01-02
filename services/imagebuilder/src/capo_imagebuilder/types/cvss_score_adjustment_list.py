"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CvssScoreAdjustmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.cvss_score_adjustment

CvssScoreAdjustmentList: TypeAlias = list[
    "capo_imagebuilder.types.cvss_score_adjustment.CvssScoreAdjustment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CvssScoreAdjustmentList:
    import capo_imagebuilder.types.cvss_score_adjustment

    out: CvssScoreAdjustmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.cvss_score_adjustment._deserialize_json(item)
        )
    return out
