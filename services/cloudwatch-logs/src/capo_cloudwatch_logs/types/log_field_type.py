"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LogFieldType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.data_type
    import capo_cloudwatch_logs.types.log_field_type
    import capo_cloudwatch_logs.types.log_fields_list


class LogFieldType(TypedDict, closed=True):
    type: NotRequired["capo_cloudwatch_logs.types.data_type.DataType"]
    """<p>The data type of the log field.</p>"""
    element: NotRequired["capo_cloudwatch_logs.types.log_field_type.LogFieldType"]
    """<p>For array or collection types, specifies the element type information.</p>"""
    fields: NotRequired["capo_cloudwatch_logs.types.log_fields_list.LogFieldsList"]
    """<p>For complex types, contains the nested field definitions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LogFieldType:
    out: LogFieldType = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("element") is not None:
        import capo_cloudwatch_logs.types.log_field_type

        out["element"] = (
            capo_cloudwatch_logs.types.log_field_type._deserialize_aws_json_1_1(
                data["element"]
            )
        )
    if data.get("fields") is not None:
        import capo_cloudwatch_logs.types.log_fields_list

        out["fields"] = (
            capo_cloudwatch_logs.types.log_fields_list._deserialize_aws_json_1_1(
                data["fields"]
            )
        )
    return out
