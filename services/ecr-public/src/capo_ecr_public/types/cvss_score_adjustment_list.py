"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CvssScoreAdjustmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.cvss_score_adjustment

CvssScoreAdjustmentList: TypeAlias = list[
    "capo_ecr_public.types.cvss_score_adjustment.CvssScoreAdjustment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CvssScoreAdjustmentList:
    import capo_ecr_public.types.cvss_score_adjustment

    out: CvssScoreAdjustmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.cvss_score_adjustment._deserialize_aws_json_1_1(item)
        )
    return out
