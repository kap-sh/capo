"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SpecializationCategory``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.specialization_id


class SpecializationCategory(TypedDict, closed=True):
    specialization_category_id: (
        "capo_marketplace_discovery.types.specialization_id.SpecializationId"
    )
    """<p>The unique identifier of the category.</p>"""
    specialization_category_name: (
        "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    )
    """<p>The name of the category displayed to you.</p>"""
    parent_specialization_id: (
        "capo_marketplace_discovery.types.specialization_id.SpecializationId"
    )
    """<p>The identifier of the parent specialization.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SpecializationCategory) -> dict:
    out: dict = {}
    out["specializationCategoryId"] = value["specialization_category_id"]
    out["specializationCategoryName"] = value["specialization_category_name"]
    out["parentSpecializationId"] = value["parent_specialization_id"]
    return out


def deserialize_json(data: dict) -> SpecializationCategory:
    out: SpecializationCategory = {}  # type: ignore[typeddict-item]
    if data.get("specializationCategoryId") is not None:
        out["specialization_category_id"] = data["specializationCategoryId"]
    else:
        out["specialization_category_id"] = ""
    if data.get("specializationCategoryName") is not None:
        out["specialization_category_name"] = data["specializationCategoryName"]
    else:
        out["specialization_category_name"] = ""
    if data.get("parentSpecializationId") is not None:
        out["parent_specialization_id"] = data["parentSpecializationId"]
    else:
        out["parent_specialization_id"] = ""
    return out
