"""Generated from Smithy shape ``com.amazonaws.datazone#OwnerProperties``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import SerializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.owner_group_properties
    import capo_datazone.types.owner_user_properties


class OwnerPropertiesUserMember(TypedDict, closed=True):
    user: "capo_datazone.types.owner_user_properties.OwnerUserProperties"


class OwnerPropertiesGroupMember(TypedDict, closed=True):
    group: "capo_datazone.types.owner_group_properties.OwnerGroupProperties"


OwnerProperties: TypeAlias = (
    OwnerPropertiesUserMember | OwnerPropertiesGroupMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: OwnerProperties) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OwnerProperties: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "user" in value:
        import capo_datazone.types.owner_user_properties

        return {
            "user": capo_datazone.types.owner_user_properties._serialize_json(
                value["user"]
            )
        }
    elif "group" in value:
        import capo_datazone.types.owner_group_properties

        return {
            "group": capo_datazone.types.owner_group_properties._serialize_json(
                value["group"]
            )
        }
    else:
        raise SerializationError("OwnerProperties: no variant present")
