"""Generated from Smithy shape ``com.amazonaws.cloudtrail#EventCategory``."""

from typing import Literal, TypeAlias

"""<p>Specifies the event category for which aggregation configuration is enabled. Valid value is Data.</p>"""
EventCategory: TypeAlias = Literal["insight",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventCategory) -> str:
    return value
