"""Generated from Smithy shape ``com.amazonaws.redshiftdata#Field``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_redshift_data.errors import DeserializationError
from capo_redshift_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_redshift_data.types.blob
    import capo_redshift_data.types.boxed_boolean
    import capo_redshift_data.types.boxed_double
    import capo_redshift_data.types.boxed_long
    import capo_redshift_data.types.string


class FieldIsNullMember(TypedDict, closed=True):
    isNull: "capo_redshift_data.types.boxed_boolean.BoxedBoolean"


class FieldBooleanValueMember(TypedDict, closed=True):
    booleanValue: "capo_redshift_data.types.boxed_boolean.BoxedBoolean"


class FieldLongValueMember(TypedDict, closed=True):
    longValue: "capo_redshift_data.types.boxed_long.BoxedLong"


class FieldDoubleValueMember(TypedDict, closed=True):
    doubleValue: "capo_redshift_data.types.boxed_double.BoxedDouble"


class FieldStringValueMember(TypedDict, closed=True):
    stringValue: "capo_redshift_data.types.string.String"


class FieldBlobValueMember(TypedDict, closed=True):
    blobValue: "capo_redshift_data.types.blob.Blob"


Field: TypeAlias = (
    FieldIsNullMember
    | FieldBooleanValueMember
    | FieldLongValueMember
    | FieldDoubleValueMember
    | FieldStringValueMember
    | FieldBlobValueMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Field:
    if data.get("isNull") is not None:
        return {"isNull": data["isNull"]}
    elif data.get("booleanValue") is not None:
        return {"booleanValue": data["booleanValue"]}
    elif data.get("longValue") is not None:
        return {"longValue": data["longValue"]}
    elif data.get("doubleValue") is not None:
        return {"doubleValue": float(data["doubleValue"])}
    elif data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("blobValue") is not None:
        import capo_redshift_data.types.blob

        return {
            "blobValue": capo_redshift_data.types.blob._deserialize_aws_json_1_1(
                data["blobValue"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Field: no recognized variant key")
