"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SpecializationDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError
from capo_marketplace_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.specialization
    import capo_marketplace_discovery.types.specialization_category


class SpecializationDetailSpecializationMember(TypedDict, closed=True):
    specialization: "capo_marketplace_discovery.types.specialization.Specialization"


class SpecializationDetailSpecializationCategoryMember(TypedDict, closed=True):
    specializationCategory: "capo_marketplace_discovery.types.specialization_category.SpecializationCategory"


SpecializationDetail: TypeAlias = (
    SpecializationDetailSpecializationMember
    | SpecializationDetailSpecializationCategoryMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SpecializationDetail:
    if data.get("specialization") is not None:
        import capo_marketplace_discovery.types.specialization

        return {
            "specialization": capo_marketplace_discovery.types.specialization._deserialize_json(
                data["specialization"]
            )
        }
    elif data.get("specializationCategory") is not None:
        import capo_marketplace_discovery.types.specialization_category

        return {
            "specializationCategory": capo_marketplace_discovery.types.specialization_category._deserialize_json(
                data["specializationCategory"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SpecializationDetail: no recognized variant key")
