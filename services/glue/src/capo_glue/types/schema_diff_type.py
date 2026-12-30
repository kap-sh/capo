"""Generated from Smithy shape ``com.amazonaws.glue#SchemaDiffType``."""

from typing import Literal, TypeAlias

SchemaDiffType: TypeAlias = Literal["SYNTAX_DIFF",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SchemaDiffType) -> str:
    return value
