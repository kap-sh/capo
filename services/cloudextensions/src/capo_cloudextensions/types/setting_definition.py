"""Generated from Smithy shape ``com.amazonaws.cloudextensions#SettingDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError, SerializationError
from capo_cloudextensions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudextensions.types.array_setting
    import capo_cloudextensions.types.boolean_setting
    import capo_cloudextensions.types.float_setting
    import capo_cloudextensions.types.group_setting
    import capo_cloudextensions.types.integer_setting
    import capo_cloudextensions.types.string_setting


class SettingDefinitionStringMember(TypedDict, closed=True):
    string: "capo_cloudextensions.types.string_setting.StringSetting"


class SettingDefinitionIntegerMember(TypedDict, closed=True):
    integer: "capo_cloudextensions.types.integer_setting.IntegerSetting"


class SettingDefinitionFloatMember(TypedDict, closed=True):
    float: "capo_cloudextensions.types.float_setting.FloatSetting"


class SettingDefinitionBooleanMember(TypedDict, closed=True):
    boolean: "capo_cloudextensions.types.boolean_setting.BooleanSetting"


class SettingDefinitionArrayMember(TypedDict, closed=True):
    array: "capo_cloudextensions.types.array_setting.ArraySetting"


class SettingDefinitionGroupMember(TypedDict, closed=True):
    group: "capo_cloudextensions.types.group_setting.GroupSetting"


SettingDefinition: TypeAlias = (
    SettingDefinitionStringMember
    | SettingDefinitionIntegerMember
    | SettingDefinitionFloatMember
    | SettingDefinitionBooleanMember
    | SettingDefinitionArrayMember
    | SettingDefinitionGroupMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: SettingDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SettingDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "string" in value:
        import capo_cloudextensions.types.string_setting

        return {
            "string": capo_cloudextensions.types.string_setting.serialize_json(
                value["string"]
            )
        }
    elif "integer" in value:
        import capo_cloudextensions.types.integer_setting

        return {
            "integer": capo_cloudextensions.types.integer_setting.serialize_json(
                value["integer"]
            )
        }
    elif "float" in value:
        import capo_cloudextensions.types.float_setting

        return {
            "float": capo_cloudextensions.types.float_setting.serialize_json(
                value["float"]
            )
        }
    elif "boolean" in value:
        import capo_cloudextensions.types.boolean_setting

        return {
            "boolean": capo_cloudextensions.types.boolean_setting.serialize_json(
                value["boolean"]
            )
        }
    elif "array" in value:
        import capo_cloudextensions.types.array_setting

        return {
            "array": capo_cloudextensions.types.array_setting.serialize_json(
                value["array"]
            )
        }
    elif "group" in value:
        import capo_cloudextensions.types.group_setting

        return {
            "group": capo_cloudextensions.types.group_setting.serialize_json(
                value["group"]
            )
        }
    else:
        raise SerializationError("SettingDefinition: no variant present")


def deserialize_json(data: dict) -> SettingDefinition:
    if data.get("string") is not None:
        import capo_cloudextensions.types.string_setting

        return {
            "string": capo_cloudextensions.types.string_setting.deserialize_json(
                data["string"]
            )
        }
    elif data.get("integer") is not None:
        import capo_cloudextensions.types.integer_setting

        return {
            "integer": capo_cloudextensions.types.integer_setting.deserialize_json(
                data["integer"]
            )
        }
    elif data.get("float") is not None:
        import capo_cloudextensions.types.float_setting

        return {
            "float": capo_cloudextensions.types.float_setting.deserialize_json(
                data["float"]
            )
        }
    elif data.get("boolean") is not None:
        import capo_cloudextensions.types.boolean_setting

        return {
            "boolean": capo_cloudextensions.types.boolean_setting.deserialize_json(
                data["boolean"]
            )
        }
    elif data.get("array") is not None:
        import capo_cloudextensions.types.array_setting

        return {
            "array": capo_cloudextensions.types.array_setting.deserialize_json(
                data["array"]
            )
        }
    elif data.get("group") is not None:
        import capo_cloudextensions.types.group_setting

        return {
            "group": capo_cloudextensions.types.group_setting.deserialize_json(
                data["group"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SettingDefinition: no recognized variant key")
