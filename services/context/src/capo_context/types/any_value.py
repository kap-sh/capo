"""Generated from Smithy shape ``com.amazonaws.context#AnyValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.bool_list_property_value
    import capo_context.types.double_list_property_value
    import capo_context.types.float_list_property_value
    import capo_context.types.int_list_property_value
    import capo_context.types.long_list_property_value
    import capo_context.types.metadata_string_value
    import capo_context.types.string_list_property_value


class AnyValueStringValueMember(TypedDict, closed=True):
    stringValue: "capo_context.types.metadata_string_value.MetadataStringValue"


class AnyValueIntValueMember(TypedDict, closed=True):
    intValue: "int"


class AnyValueLongValueMember(TypedDict, closed=True):
    longValue: "int"


class AnyValueBoolValueMember(TypedDict, closed=True):
    boolValue: "bool"


class AnyValueFloatValueMember(TypedDict, closed=True):
    floatValue: "float"


class AnyValueDoubleValueMember(TypedDict, closed=True):
    doubleValue: "float"


class AnyValueStringListValueMember(TypedDict, closed=True):
    stringListValue: (
        "capo_context.types.string_list_property_value.StringListPropertyValue"
    )


class AnyValueIntListValueMember(TypedDict, closed=True):
    intListValue: "capo_context.types.int_list_property_value.IntListPropertyValue"


class AnyValueLongListValueMember(TypedDict, closed=True):
    longListValue: "capo_context.types.long_list_property_value.LongListPropertyValue"


class AnyValueFloatListValueMember(TypedDict, closed=True):
    floatListValue: (
        "capo_context.types.float_list_property_value.FloatListPropertyValue"
    )


class AnyValueDoubleListValueMember(TypedDict, closed=True):
    doubleListValue: (
        "capo_context.types.double_list_property_value.DoubleListPropertyValue"
    )


class AnyValueBoolListValueMember(TypedDict, closed=True):
    boolListValue: "capo_context.types.bool_list_property_value.BoolListPropertyValue"


AnyValue: TypeAlias = (
    AnyValueStringValueMember
    | AnyValueIntValueMember
    | AnyValueLongValueMember
    | AnyValueBoolValueMember
    | AnyValueFloatValueMember
    | AnyValueDoubleValueMember
    | AnyValueStringListValueMember
    | AnyValueIntListValueMember
    | AnyValueLongListValueMember
    | AnyValueFloatListValueMember
    | AnyValueDoubleListValueMember
    | AnyValueBoolListValueMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnyValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AnyValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "stringValue" in value:
        return {"stringValue": value["stringValue"]}
    elif "intValue" in value:
        return {"intValue": value["intValue"]}
    elif "longValue" in value:
        return {"longValue": value["longValue"]}
    elif "boolValue" in value:
        return {"boolValue": value["boolValue"]}
    elif "floatValue" in value:
        return {"floatValue": value["floatValue"]}
    elif "doubleValue" in value:
        return {"doubleValue": value["doubleValue"]}
    elif "stringListValue" in value:
        import capo_context.types.string_list_property_value

        return {
            "stringListValue": capo_context.types.string_list_property_value._serialize_cbor(
                value["stringListValue"]
            )
        }
    elif "intListValue" in value:
        import capo_context.types.int_list_property_value

        return {
            "intListValue": capo_context.types.int_list_property_value._serialize_cbor(
                value["intListValue"]
            )
        }
    elif "longListValue" in value:
        import capo_context.types.long_list_property_value

        return {
            "longListValue": capo_context.types.long_list_property_value._serialize_cbor(
                value["longListValue"]
            )
        }
    elif "floatListValue" in value:
        import capo_context.types.float_list_property_value

        return {
            "floatListValue": capo_context.types.float_list_property_value._serialize_cbor(
                value["floatListValue"]
            )
        }
    elif "doubleListValue" in value:
        import capo_context.types.double_list_property_value

        return {
            "doubleListValue": capo_context.types.double_list_property_value._serialize_cbor(
                value["doubleListValue"]
            )
        }
    elif "boolListValue" in value:
        import capo_context.types.bool_list_property_value

        return {
            "boolListValue": capo_context.types.bool_list_property_value._serialize_cbor(
                value["boolListValue"]
            )
        }
    else:
        raise SerializationError("AnyValue: no variant present")


def _deserialize_cbor(data: dict) -> AnyValue:
    if data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("intValue") is not None:
        return {"intValue": data["intValue"]}
    elif data.get("longValue") is not None:
        return {"longValue": data["longValue"]}
    elif data.get("boolValue") is not None:
        return {"boolValue": data["boolValue"]}
    elif data.get("floatValue") is not None:
        return {"floatValue": float(data["floatValue"])}
    elif data.get("doubleValue") is not None:
        return {"doubleValue": float(data["doubleValue"])}
    elif data.get("stringListValue") is not None:
        import capo_context.types.string_list_property_value

        return {
            "stringListValue": capo_context.types.string_list_property_value._deserialize_cbor(
                data["stringListValue"]
            )
        }
    elif data.get("intListValue") is not None:
        import capo_context.types.int_list_property_value

        return {
            "intListValue": capo_context.types.int_list_property_value._deserialize_cbor(
                data["intListValue"]
            )
        }
    elif data.get("longListValue") is not None:
        import capo_context.types.long_list_property_value

        return {
            "longListValue": capo_context.types.long_list_property_value._deserialize_cbor(
                data["longListValue"]
            )
        }
    elif data.get("floatListValue") is not None:
        import capo_context.types.float_list_property_value

        return {
            "floatListValue": capo_context.types.float_list_property_value._deserialize_cbor(
                data["floatListValue"]
            )
        }
    elif data.get("doubleListValue") is not None:
        import capo_context.types.double_list_property_value

        return {
            "doubleListValue": capo_context.types.double_list_property_value._deserialize_cbor(
                data["doubleListValue"]
            )
        }
    elif data.get("boolListValue") is not None:
        import capo_context.types.bool_list_property_value

        return {
            "boolListValue": capo_context.types.bool_list_property_value._deserialize_cbor(
                data["boolListValue"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AnyValue: no recognized variant key")
