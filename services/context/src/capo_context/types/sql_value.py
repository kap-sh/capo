"""Generated from Smithy shape ``com.amazonaws.context#SqlValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.sql_string_value


class SqlValueNullValueMember(TypedDict, closed=True):
    nullValue: "bool"


class SqlValueBooleanValueMember(TypedDict, closed=True):
    booleanValue: "bool"


class SqlValueLongValueMember(TypedDict, closed=True):
    longValue: "int"


class SqlValueDoubleValueMember(TypedDict, closed=True):
    doubleValue: "float"


class SqlValueStringValueMember(TypedDict, closed=True):
    stringValue: "capo_context.types.sql_string_value.SqlStringValue"


class SqlValueBlobValueMember(TypedDict, closed=True):
    blobValue: "bytes"


class SqlValueJsonValueMember(TypedDict, closed=True):
    jsonValue: "capo_context.types.sql_string_value.SqlStringValue"


SqlValue: TypeAlias = (
    SqlValueNullValueMember
    | SqlValueBooleanValueMember
    | SqlValueLongValueMember
    | SqlValueDoubleValueMember
    | SqlValueStringValueMember
    | SqlValueBlobValueMember
    | SqlValueJsonValueMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SqlValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "nullValue" in value:
        return {"nullValue": value["nullValue"]}
    elif "booleanValue" in value:
        return {"booleanValue": value["booleanValue"]}
    elif "longValue" in value:
        return {"longValue": value["longValue"]}
    elif "doubleValue" in value:
        return {"doubleValue": value["doubleValue"]}
    elif "stringValue" in value:
        return {"stringValue": value["stringValue"]}
    elif "blobValue" in value:
        import capo_context.types._prelude.blob

        return {
            "blobValue": capo_context.types._prelude.blob.serialize_cbor(
                value["blobValue"]
            )
        }
    elif "jsonValue" in value:
        return {"jsonValue": value["jsonValue"]}
    else:
        raise SerializationError("SqlValue: no variant present")


def deserialize_cbor(data: dict) -> SqlValue:
    if data.get("nullValue") is not None:
        return {"nullValue": data["nullValue"]}
    elif data.get("booleanValue") is not None:
        return {"booleanValue": data["booleanValue"]}
    elif data.get("longValue") is not None:
        return {"longValue": data["longValue"]}
    elif data.get("doubleValue") is not None:
        return {"doubleValue": float(data["doubleValue"])}
    elif data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("blobValue") is not None:
        import capo_context.types._prelude.blob

        return {
            "blobValue": capo_context.types._prelude.blob.deserialize_cbor(
                data["blobValue"]
            )
        }
    elif data.get("jsonValue") is not None:
        return {"jsonValue": data["jsonValue"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SqlValue: no recognized variant key")
