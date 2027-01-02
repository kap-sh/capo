"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#DateTime``."""

import datetime
from typing import TypeAlias

"""<p>A date and time in ISO 8601 date-time format, such as <code>2023-05-01T20:37:46Z</code>.</p>"""
DateTime: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DateTime) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def _deserialize_aws_json_1_0(data: str) -> DateTime:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
