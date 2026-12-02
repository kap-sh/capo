"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListingCaseStudy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.case_study_title
    import capo_marketplace_catalog.types.entity_id
    import capo_marketplace_catalog.types.rationale


class ListingCaseStudy(TypedDict, closed=True):
    id: "capo_marketplace_catalog.types.entity_id.EntityId"
    """<p>The ID of the case study entity. Identify a case study by this ID and not by <code>Title</code>, which you can edit.</p>"""
    title: "capo_marketplace_catalog.types.case_study_title.CaseStudyTitle"
    """<p>The title of the case study.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why this case study was selected.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListingCaseStudy) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Title"] = value["title"]
    out["Rationale"] = value["rationale"]
    return out


def deserialize_json(data: dict) -> ListingCaseStudy:
    out: ListingCaseStudy = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    else:
        out["title"] = ""
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    return out
