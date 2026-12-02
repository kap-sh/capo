"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CaseStudiesSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_negative_count


class CaseStudiesSummary(TypedDict, closed=True):
    case_study_count: (
        "capo_marketplace_discovery.types.non_negative_count.NonNegativeCount"
    )
    """<p>The total number of case studies associated with the listing.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CaseStudiesSummary) -> dict:
    out: dict = {}
    out["caseStudyCount"] = value["case_study_count"]
    return out


def deserialize_json(data: dict) -> CaseStudiesSummary:
    out: CaseStudiesSummary = {}  # type: ignore[typeddict-item]
    if data.get("caseStudyCount") is not None:
        out["case_study_count"] = data["caseStudyCount"]
    else:
        out["case_study_count"] = 0
    return out
