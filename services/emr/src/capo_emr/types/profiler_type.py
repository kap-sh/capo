"""Generated from Smithy shape ``com.amazonaws.emr#ProfilerType``."""

from typing import Literal, TypeAlias

ProfilerType: TypeAlias = Literal[
    "SHS",
    "TEZUI",
    "YTS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProfilerType) -> str:
    return value
