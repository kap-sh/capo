"""Generated from Smithy shape ``com.amazonaws.connect#PredefinedAttributeValues``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError, SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute_string_values_list


class PredefinedAttributeValuesStringListMember(TypedDict, closed=True):
    StringList: "capo_connect.types.predefined_attribute_string_values_list.PredefinedAttributeStringValuesList"


PredefinedAttributeValues: TypeAlias = (
    PredefinedAttributeValuesStringListMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PredefinedAttributeValues) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PredefinedAttributeValues: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StringList" in value:
        import capo_connect.types.predefined_attribute_string_values_list

        return {
            "StringList": capo_connect.types.predefined_attribute_string_values_list._serialize_json(
                value["StringList"]
            )
        }
    else:
        raise SerializationError("PredefinedAttributeValues: no variant present")


def _deserialize_json(data: dict) -> PredefinedAttributeValues:
    if data.get("StringList") is not None:
        import capo_connect.types.predefined_attribute_string_values_list

        return {
            "StringList": capo_connect.types.predefined_attribute_string_values_list._deserialize_json(
                data["StringList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "PredefinedAttributeValues: no recognized variant key"
        )
