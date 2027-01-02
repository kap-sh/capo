"""Generated from Smithy shape ``com.amazonaws.context#FilterValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import SerializationError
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
def _serialize_cbor(value: FilterValue) -> dict:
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
            "stringListValue": capo_context.types.filter_string_list_value._serialize_cbor(
                value["stringListValue"]
            )
        }
    else:
        raise SerializationError("FilterValue: no variant present")
