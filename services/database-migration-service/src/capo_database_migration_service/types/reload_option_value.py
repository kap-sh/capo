"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReloadOptionValue``."""

from typing import Literal, TypeAlias

ReloadOptionValue: TypeAlias = Literal[
    "data-reload",
    "validate-only",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReloadOptionValue) -> str:
    return value
