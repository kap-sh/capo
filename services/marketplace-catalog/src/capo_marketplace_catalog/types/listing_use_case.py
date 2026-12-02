"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListingUseCase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.rationale
    import capo_marketplace_catalog.types.use_case_details
    import capo_marketplace_catalog.types.use_case_id
    import capo_marketplace_catalog.types.use_case_rank
    import capo_marketplace_catalog.types.use_case_taxonomy_value


class ListingUseCase(TypedDict, closed=True):
    id: "capo_marketplace_catalog.types.use_case_id.UseCaseId"
    """<p>The unique identifier of the use case.</p>"""
    rank: "capo_marketplace_catalog.types.use_case_rank.UseCaseRank"
    """<p>The rank of the use case. A rank of 1 is the strongest match. Valid values range from 1 to 5.</p>"""
    name: "capo_marketplace_catalog.types.use_case_taxonomy_value.UseCaseTaxonomyValue"
    """<p>The name of the use case.</p>"""
    group: "capo_marketplace_catalog.types.use_case_taxonomy_value.UseCaseTaxonomyValue"
    """<p>The group of the use case in the taxonomy.</p>"""
    subgroup: (
        "capo_marketplace_catalog.types.use_case_taxonomy_value.UseCaseTaxonomyValue"
    )
    """<p>The subgroup of the use case in the taxonomy.</p>"""
    use_case_details: NotRequired[
        "capo_marketplace_catalog.types.use_case_details.UseCaseDetails"
    ]
    """<p>How the solution serves the use case.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why this use case is recommended.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListingUseCase) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Rank"] = value["rank"]
    out["Name"] = value["name"]
    out["Group"] = value["group"]
    out["Subgroup"] = value["subgroup"]
    if "use_case_details" in value:
        out["UseCaseDetails"] = value["use_case_details"]
    out["Rationale"] = value["rationale"]
    return out


def deserialize_json(data: dict) -> ListingUseCase:
    out: ListingUseCase = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Rank") is not None:
        out["rank"] = data["Rank"]
    else:
        out["rank"] = 0
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Group") is not None:
        out["group"] = data["Group"]
    else:
        out["group"] = ""
    if data.get("Subgroup") is not None:
        out["subgroup"] = data["Subgroup"]
    else:
        out["subgroup"] = ""
    if data.get("UseCaseDetails") is not None:
        out["use_case_details"] = data["UseCaseDetails"]
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    return out
