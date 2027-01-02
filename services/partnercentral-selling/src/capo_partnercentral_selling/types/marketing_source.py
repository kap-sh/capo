"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#MarketingSource``."""

from typing import Literal, TypeAlias, cast

"""<p>The source of the marketing activity. Valid values are <code>Marketing Activity</code> and <code>None</code>.</p>"""
MarketingSource: TypeAlias = Literal[
    "Marketing Activity",
    "None",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MarketingSource) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> MarketingSource:
    return cast(MarketingSource, data)
