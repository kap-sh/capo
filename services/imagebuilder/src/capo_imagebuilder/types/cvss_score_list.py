"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CvssScoreList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.cvss_score

CvssScoreList: TypeAlias = list["capo_imagebuilder.types.cvss_score.CvssScore"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CvssScoreList:
    import capo_imagebuilder.types.cvss_score

    out: CvssScoreList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.cvss_score._deserialize_json(item))
    return out
