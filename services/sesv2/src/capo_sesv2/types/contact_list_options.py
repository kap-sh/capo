"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactListOptions``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_sesv2.errors import DeserializationError, SerializationError
from capo_sesv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sesv2.types.configuration_set_list_management_options
    import capo_sesv2.types.no_contact_list_options


class ContactListOptionsNoContactListOptionsMember(TypedDict, closed=True):
    NoContactListOptions: (
        "capo_sesv2.types.no_contact_list_options.NoContactListOptions"
    )


class ContactListOptionsListManagementOptionsMember(TypedDict, closed=True):
    ListManagementOptions: "capo_sesv2.types.configuration_set_list_management_options.ConfigurationSetListManagementOptions"


ContactListOptions: TypeAlias = (
    ContactListOptionsNoContactListOptionsMember
    | ContactListOptionsListManagementOptionsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ContactListOptions) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContactListOptions: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "NoContactListOptions" in value:
        import capo_sesv2.types.no_contact_list_options

        return {
            "NoContactListOptions": capo_sesv2.types.no_contact_list_options._serialize_json(
                value["NoContactListOptions"]
            )
        }
    elif "ListManagementOptions" in value:
        import capo_sesv2.types.configuration_set_list_management_options

        return {
            "ListManagementOptions": capo_sesv2.types.configuration_set_list_management_options._serialize_json(
                value["ListManagementOptions"]
            )
        }
    else:
        raise SerializationError("ContactListOptions: no variant present")


def _deserialize_json(data: dict) -> ContactListOptions:
    if data.get("NoContactListOptions") is not None:
        import capo_sesv2.types.no_contact_list_options

        return {
            "NoContactListOptions": capo_sesv2.types.no_contact_list_options._deserialize_json(
                data["NoContactListOptions"]
            )
        }
    elif data.get("ListManagementOptions") is not None:
        import capo_sesv2.types.configuration_set_list_management_options

        return {
            "ListManagementOptions": capo_sesv2.types.configuration_set_list_management_options._deserialize_json(
                data["ListManagementOptions"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ContactListOptions: no recognized variant key")
