"""Generated from Smithy shape ``com.amazonaws.connectcases#AuditEventFieldValueUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import DeserializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.empty_field_value


class AuditEventFieldValueUnionStringValueMember(TypedDict, closed=True):
    stringValue: "str"


class AuditEventFieldValueUnionDoubleValueMember(TypedDict, closed=True):
    doubleValue: "float"


class AuditEventFieldValueUnionBooleanValueMember(TypedDict, closed=True):
    booleanValue: "bool"


class AuditEventFieldValueUnionEmptyValueMember(TypedDict, closed=True):
    emptyValue: "capo_connectcases.types.empty_field_value.EmptyFieldValue"


class AuditEventFieldValueUnionUserArnValueMember(TypedDict, closed=True):
    userArnValue: "str"


AuditEventFieldValueUnion: TypeAlias = (
    AuditEventFieldValueUnionStringValueMember
    | AuditEventFieldValueUnionDoubleValueMember
    | AuditEventFieldValueUnionBooleanValueMember
    | AuditEventFieldValueUnionEmptyValueMember
    | AuditEventFieldValueUnionUserArnValueMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuditEventFieldValueUnion:
    if data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("doubleValue") is not None:
        return {"doubleValue": float(data["doubleValue"])}
    elif data.get("booleanValue") is not None:
        return {"booleanValue": data["booleanValue"]}
    elif data.get("emptyValue") is not None:
        import capo_connectcases.types.empty_field_value

        return {
            "emptyValue": capo_connectcases.types.empty_field_value._deserialize_json(
                data["emptyValue"]
            )
        }
    elif data.get("userArnValue") is not None:
        return {"userArnValue": data["userArnValue"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "AuditEventFieldValueUnion: no recognized variant key"
        )
