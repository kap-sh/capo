"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#CaseStudiesAlternative``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.case_study_list
    import capo_marketplace_catalog.types.rationale


class CaseStudiesAlternative(TypedDict, closed=True):
    value: "capo_marketplace_catalog.types.case_study_list.CaseStudyList"
    """<p>The proposed case studies.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why this set of case studies fits the solution.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CaseStudiesAlternative) -> dict:
    out: dict = {}
    import capo_marketplace_catalog.types.case_study_list

    out["Value"] = capo_marketplace_catalog.types.case_study_list.serialize_json(
        value["value"]
    )
    out["Rationale"] = value["rationale"]
    return out


def deserialize_json(data: dict) -> CaseStudiesAlternative:
    out: CaseStudiesAlternative = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_marketplace_catalog.types.case_study_list

        out["value"] = capo_marketplace_catalog.types.case_study_list.deserialize_json(
            data["Value"]
        )
    else:
        out["value"] = []
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    return out
