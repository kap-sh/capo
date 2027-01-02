"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAttributeValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qbusiness.errors import DeserializationError, SerializationError
from capo_qbusiness.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qbusiness.types.document_attribute_string_list_value
    import capo_qbusiness.types.document_attribute_string_value
    import capo_qbusiness.types.long
    import capo_qbusiness.types.timestamp


class DocumentAttributeValueStringValueMember(TypedDict, closed=True):
    stringValue: "capo_qbusiness.types.document_attribute_string_value.DocumentAttributeStringValue"


class DocumentAttributeValueStringListValueMember(TypedDict, closed=True):
    stringListValue: "capo_qbusiness.types.document_attribute_string_list_value.DocumentAttributeStringListValue"


class DocumentAttributeValueLongValueMember(TypedDict, closed=True):
    longValue: "capo_qbusiness.types.long.Long"


class DocumentAttributeValueDateValueMember(TypedDict, closed=True):
    dateValue: "capo_qbusiness.types.timestamp.Timestamp"


DocumentAttributeValue: TypeAlias = (
    DocumentAttributeValueStringValueMember
    | DocumentAttributeValueStringListValueMember
    | DocumentAttributeValueLongValueMember
    | DocumentAttributeValueDateValueMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentAttributeValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DocumentAttributeValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "stringValue" in value:
        return {"stringValue": value["stringValue"]}
    elif "stringListValue" in value:
        import capo_qbusiness.types.document_attribute_string_list_value

        return {
            "stringListValue": capo_qbusiness.types.document_attribute_string_list_value._serialize_json(
                value["stringListValue"]
            )
        }
    elif "longValue" in value:
        return {"longValue": value["longValue"]}
    elif "dateValue" in value:
        import capo_qbusiness.types.timestamp

        return {
            "dateValue": capo_qbusiness.types.timestamp._serialize_json(
                value["dateValue"]
            )
        }
    else:
        raise SerializationError("DocumentAttributeValue: no variant present")


def _deserialize_json(data: dict) -> DocumentAttributeValue:
    if data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("stringListValue") is not None:
        import capo_qbusiness.types.document_attribute_string_list_value

        return {
            "stringListValue": capo_qbusiness.types.document_attribute_string_list_value._deserialize_json(
                data["stringListValue"]
            )
        }
    elif data.get("longValue") is not None:
        return {"longValue": data["longValue"]}
    elif data.get("dateValue") is not None:
        import capo_qbusiness.types.timestamp

        return {
            "dateValue": capo_qbusiness.types.timestamp._deserialize_json(
                data["dateValue"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DocumentAttributeValue: no recognized variant key")
