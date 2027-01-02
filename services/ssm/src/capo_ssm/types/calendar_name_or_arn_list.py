"""Generated from Smithy shape ``com.amazonaws.ssm#CalendarNameOrARNList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.calendar_name_or_arn

CalendarNameOrARNList: TypeAlias = list[
    "capo_ssm.types.calendar_name_or_arn.CalendarNameOrARN"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CalendarNameOrARNList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> CalendarNameOrARNList:
    return [item for item in data if item is not None]
