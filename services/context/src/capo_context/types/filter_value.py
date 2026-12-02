"""Generated from Smithy shape ``com.amazonaws.context#FilterValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.entity_filter_value
    import capo_context.types.filter_string_list_value


class FilterValueStringValueMember(TypedDict, closed=True):
    stringValue: "capo_context.types.entity_filter_value.EntityFilterValue"


class FilterValueNumberValueMember(TypedDict, closed=True):
    numberValue: "float"


class FilterValueBooleanValueMember(TypedDict, closed=True):
    booleanValue: "bool"


class FilterValueStringListValueMember(TypedDict, closed=True):
    stringListValue: "capo_context.types.filter_string_list_value.FilterStringListValue"


FilterValue: TypeAlias = (
    FilterValueStringValueMember
    | FilterValueNumberValueMember
    | FilterValueBooleanValueMember
    | FilterValueStringListValueMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FilterValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FilterValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "stringValue" in value:
        return {"stringValue": value["stringValue"]}
    elif "numberValue" in value:
        return {"numberValue": value["numberValue"]}
    elif "booleanValue" in value:
        return {"booleanValue": value["booleanValue"]}
    elif "stringListValue" in value:
        import capo_context.types.filter_string_list_value

        return {
            "stringListValue": capo_context.types.filter_string_list_value.serialize_cbor(
                value["stringListValue"]
            )
        }
    else:
        raise SerializationError("FilterValue: no variant present")


def deserialize_cbor(data: dict) -> FilterValue:
    if data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("numberValue") is not None:
        return {"numberValue": float(data["numberValue"])}
    elif data.get("booleanValue") is not None:
        return {"booleanValue": data["booleanValue"]}
    elif data.get("stringListValue") is not None:
        import capo_context.types.filter_string_list_value

        return {
            "stringListValue": capo_context.types.filter_string_list_value.deserialize_cbor(
                data["stringListValue"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FilterValue: no recognized variant key")
