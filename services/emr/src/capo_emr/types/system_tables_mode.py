"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesMode``."""

from typing import Literal, TypeAlias, cast

"""<p>Which system tables are enabled for a platform: <code>ALL</code> (every table type) or <code>NONE</code> (no table types).</p>"""
SystemTablesMode: TypeAlias = Literal[
    "ALL",
    "NONE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemTablesMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SystemTablesMode:
    return cast(SystemTablesMode, data)
