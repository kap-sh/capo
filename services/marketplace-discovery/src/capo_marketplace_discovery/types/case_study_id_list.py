"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CaseStudyIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.case_study_id

CaseStudyIdList: TypeAlias = list[
    "capo_marketplace_discovery.types.case_study_id.CaseStudyId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CaseStudyIdList:
    return [item for item in data if item is not None]
