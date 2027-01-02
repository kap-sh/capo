"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#FilterValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_selling.errors import SerializationError
from capo_partnercentral_selling.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.account_filter_string_list
    import capo_partnercentral_selling.types.date_time


class FilterValueStringValueMember(TypedDict, closed=True):
    StringValue: "str"


class FilterValueStringListValueMember(TypedDict, closed=True):
    StringListValue: "capo_partnercentral_selling.types.account_filter_string_list.AccountFilterStringList"


class FilterValueLongValueMember(TypedDict, closed=True):
    LongValue: "int"


class FilterValueDateValueMember(TypedDict, closed=True):
    DateValue: "capo_partnercentral_selling.types.date_time.DateTime"


FilterValue: TypeAlias = (
    FilterValueStringValueMember
    | FilterValueStringListValueMember
    | FilterValueLongValueMember
    | FilterValueDateValueMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FilterValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StringValue" in value:
        return {"StringValue": value["StringValue"]}
    elif "StringListValue" in value:
        import capo_partnercentral_selling.types.account_filter_string_list

        return {
            "StringListValue": capo_partnercentral_selling.types.account_filter_string_list._serialize_aws_json_1_0(
                value["StringListValue"]
            )
        }
    elif "LongValue" in value:
        return {"LongValue": value["LongValue"]}
    elif "DateValue" in value:
        import capo_partnercentral_selling.types.date_time

        return {
            "DateValue": capo_partnercentral_selling.types.date_time._serialize_aws_json_1_0(
                value["DateValue"]
            )
        }
    else:
        raise SerializationError("FilterValue: no variant present")
