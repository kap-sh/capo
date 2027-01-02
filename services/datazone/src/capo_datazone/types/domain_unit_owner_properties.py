"""Generated from Smithy shape ``com.amazonaws.datazone#DomainUnitOwnerProperties``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.domain_unit_group_properties
    import capo_datazone.types.domain_unit_user_properties


class DomainUnitOwnerPropertiesUserMember(TypedDict, closed=True):
    user: "capo_datazone.types.domain_unit_user_properties.DomainUnitUserProperties"


class DomainUnitOwnerPropertiesGroupMember(TypedDict, closed=True):
    group: "capo_datazone.types.domain_unit_group_properties.DomainUnitGroupProperties"


DomainUnitOwnerProperties: TypeAlias = (
    DomainUnitOwnerPropertiesUserMember
    | DomainUnitOwnerPropertiesGroupMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainUnitOwnerProperties:
    if data.get("user") is not None:
        import capo_datazone.types.domain_unit_user_properties

        return {
            "user": capo_datazone.types.domain_unit_user_properties._deserialize_json(
                data["user"]
            )
        }
    elif data.get("group") is not None:
        import capo_datazone.types.domain_unit_group_properties

        return {
            "group": capo_datazone.types.domain_unit_group_properties._deserialize_json(
                data["group"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "DomainUnitOwnerProperties: no recognized variant key"
        )
