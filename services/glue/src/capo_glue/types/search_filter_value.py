"""Generated from Smithy shape ``com.amazonaws.glue#SearchFilterValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_glue.errors import SerializationError
from capo_glue.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_glue.types.search_filter_long_value
    import capo_glue.types.search_filter_string_value


class SearchFilterValueStringValueMember(TypedDict, closed=True):
    StringValue: "capo_glue.types.search_filter_string_value.SearchFilterStringValue"


class SearchFilterValueLongValueMember(TypedDict, closed=True):
    LongValue: "capo_glue.types.search_filter_long_value.SearchFilterLongValue"


SearchFilterValue: TypeAlias = (
    SearchFilterValueStringValueMember
    | SearchFilterValueLongValueMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchFilterValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SearchFilterValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StringValue" in value:
        return {"StringValue": value["StringValue"]}
    elif "LongValue" in value:
        return {"LongValue": value["LongValue"]}
    else:
        raise SerializationError("SearchFilterValue: no variant present")
