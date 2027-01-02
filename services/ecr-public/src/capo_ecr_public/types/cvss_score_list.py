"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CvssScoreList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.cvss_score

CvssScoreList: TypeAlias = list["capo_ecr_public.types.cvss_score.CvssScore"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CvssScoreList:
    import capo_ecr_public.types.cvss_score

    out: CvssScoreList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr_public.types.cvss_score._deserialize_aws_json_1_1(item))
    return out
