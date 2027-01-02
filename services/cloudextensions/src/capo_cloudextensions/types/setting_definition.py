"""Generated from Smithy shape ``com.amazonaws.cloudextensions#SettingDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError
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
def _deserialize_json(data: dict) -> SettingDefinition:
    if data.get("string") is not None:
        import capo_cloudextensions.types.string_setting

        return {
            "string": capo_cloudextensions.types.string_setting._deserialize_json(
                data["string"]
            )
        }
    elif data.get("integer") is not None:
        import capo_cloudextensions.types.integer_setting

        return {
            "integer": capo_cloudextensions.types.integer_setting._deserialize_json(
                data["integer"]
            )
        }
    elif data.get("float") is not None:
        import capo_cloudextensions.types.float_setting

        return {
            "float": capo_cloudextensions.types.float_setting._deserialize_json(
                data["float"]
            )
        }
    elif data.get("boolean") is not None:
        import capo_cloudextensions.types.boolean_setting

        return {
            "boolean": capo_cloudextensions.types.boolean_setting._deserialize_json(
                data["boolean"]
            )
        }
    elif data.get("array") is not None:
        import capo_cloudextensions.types.array_setting

        return {
            "array": capo_cloudextensions.types.array_setting._deserialize_json(
                data["array"]
            )
        }
    elif data.get("group") is not None:
        import capo_cloudextensions.types.group_setting

        return {
            "group": capo_cloudextensions.types.group_setting._deserialize_json(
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
