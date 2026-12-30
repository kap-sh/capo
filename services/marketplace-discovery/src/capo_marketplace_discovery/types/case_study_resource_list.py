"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CaseStudyResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.case_study_resource

CaseStudyResourceList: TypeAlias = list[
    "capo_marketplace_discovery.types.case_study_resource.CaseStudyResource"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CaseStudyResourceList:
    import capo_marketplace_discovery.types.case_study_resource

    out: CaseStudyResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.case_study_resource.deserialize_json(item)
        )
    return out
