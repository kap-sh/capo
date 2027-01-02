"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#FlagAttributeValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_appconfigcloudextension.errors import DeserializationError
from capo_appconfigcloudextension.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.flag_attribute_number_list
    import capo_appconfigcloudextension.types.flag_attribute_string_list


class FlagAttributeValueStringMember(TypedDict, closed=True):
    string: "str"


class FlagAttributeValueNumberMember(TypedDict, closed=True):
    number: "float"


class FlagAttributeValueBooleanMember(TypedDict, closed=True):
    boolean: "bool"


class FlagAttributeValueStringListMember(TypedDict, closed=True):
    stringList: "capo_appconfigcloudextension.types.flag_attribute_string_list.FlagAttributeStringList"


class FlagAttributeValueNumberListMember(TypedDict, closed=True):
    numberList: "capo_appconfigcloudextension.types.flag_attribute_number_list.FlagAttributeNumberList"


FlagAttributeValue: TypeAlias = (
    FlagAttributeValueStringMember
    | FlagAttributeValueNumberMember
    | FlagAttributeValueBooleanMember
    | FlagAttributeValueStringListMember
    | FlagAttributeValueNumberListMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FlagAttributeValue:
    if data.get("string") is not None:
        return {"string": data["string"]}
    elif data.get("number") is not None:
        return {"number": float(data["number"])}
    elif data.get("boolean") is not None:
        return {"boolean": data["boolean"]}
    elif data.get("stringList") is not None:
        import capo_appconfigcloudextension.types.flag_attribute_string_list

        return {
            "stringList": capo_appconfigcloudextension.types.flag_attribute_string_list._deserialize_aws_json_1_1(
                data["stringList"]
            )
        }
    elif data.get("numberList") is not None:
        import capo_appconfigcloudextension.types.flag_attribute_number_list

        return {
            "numberList": capo_appconfigcloudextension.types.flag_attribute_number_list._deserialize_aws_json_1_1(
                data["numberList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FlagAttributeValue: no recognized variant key")
