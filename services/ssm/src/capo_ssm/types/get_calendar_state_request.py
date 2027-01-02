"""Generated from Smithy shape ``com.amazonaws.ssm#GetCalendarStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.calendar_name_or_arn_list
    import capo_ssm.types.iso8601_string


class GetCalendarStateRequest(TypedDict, closed=True):
    calendar_names: "capo_ssm.types.calendar_name_or_arn_list.CalendarNameOrARNList"
    """<p>The names of Amazon Resource Names (ARNs) of the Systems Manager documents (SSM documents) that represent the calendar entries for which you want to get the state.</p>"""
    at_time: NotRequired["capo_ssm.types.iso8601_string.ISO8601String"]
    """<p>(Optional) The specific time for which you want to get calendar state information, in <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601</a> format. If you don't specify a value or <code>AtTime</code>, the current time is used.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetCalendarStateRequest) -> dict:
    out: dict = {}
    import capo_ssm.types.calendar_name_or_arn_list

    out["CalendarNames"] = (
        capo_ssm.types.calendar_name_or_arn_list._serialize_aws_json_1_1(
            value["calendar_names"]
        )
    )
    if "at_time" in value:
        out["AtTime"] = value["at_time"]
    return out
