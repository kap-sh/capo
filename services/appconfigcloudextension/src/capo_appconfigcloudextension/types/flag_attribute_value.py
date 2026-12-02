"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#FlagAttributeValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_appconfigcloudextension.errors import DeserializationError, SerializationError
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
def serialize_aws_json_1_1(value: FlagAttributeValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FlagAttributeValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "string" in value:
        return {"string": value["string"]}
    elif "number" in value:
        return {
            "number": (
                "NaN"
                if value["number"] != value["number"]
                else "Infinity"
                if value["number"] == float("inf")
                else "-Infinity"
                if value["number"] == float("-inf")
                else value["number"]
            )
        }
    elif "boolean" in value:
        return {"boolean": value["boolean"]}
    elif "stringList" in value:
        import capo_appconfigcloudextension.types.flag_attribute_string_list

        return {
            "stringList": capo_appconfigcloudextension.types.flag_attribute_string_list.serialize_aws_json_1_1(
                value["stringList"]
            )
        }
    elif "numberList" in value:
        import capo_appconfigcloudextension.types.flag_attribute_number_list

        return {
            "numberList": capo_appconfigcloudextension.types.flag_attribute_number_list.serialize_aws_json_1_1(
                value["numberList"]
            )
        }
    else:
        raise SerializationError("FlagAttributeValue: no variant present")


def deserialize_aws_json_1_1(data: dict) -> FlagAttributeValue:
    if data.get("string") is not None:
        return {"string": data["string"]}
    elif data.get("number") is not None:
        return {"number": float(data["number"])}
    elif data.get("boolean") is not None:
        return {"boolean": data["boolean"]}
    elif data.get("stringList") is not None:
        import capo_appconfigcloudextension.types.flag_attribute_string_list

        return {
            "stringList": capo_appconfigcloudextension.types.flag_attribute_string_list.deserialize_aws_json_1_1(
                data["stringList"]
            )
        }
    elif data.get("numberList") is not None:
        import capo_appconfigcloudextension.types.flag_attribute_number_list

        return {
            "numberList": capo_appconfigcloudextension.types.flag_attribute_number_list.deserialize_aws_json_1_1(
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
