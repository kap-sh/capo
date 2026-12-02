"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SpecializationDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError, SerializationError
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
def serialize_json(value: SpecializationDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SpecializationDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "specialization" in value:
        import capo_marketplace_discovery.types.specialization

        return {
            "specialization": capo_marketplace_discovery.types.specialization.serialize_json(
                value["specialization"]
            )
        }
    elif "specializationCategory" in value:
        import capo_marketplace_discovery.types.specialization_category

        return {
            "specializationCategory": capo_marketplace_discovery.types.specialization_category.serialize_json(
                value["specializationCategory"]
            )
        }
    else:
        raise SerializationError("SpecializationDetail: no variant present")


def deserialize_json(data: dict) -> SpecializationDetail:
    if data.get("specialization") is not None:
        import capo_marketplace_discovery.types.specialization

        return {
            "specialization": capo_marketplace_discovery.types.specialization.deserialize_json(
                data["specialization"]
            )
        }
    elif data.get("specializationCategory") is not None:
        import capo_marketplace_discovery.types.specialization_category

        return {
            "specializationCategory": capo_marketplace_discovery.types.specialization_category.deserialize_json(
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
