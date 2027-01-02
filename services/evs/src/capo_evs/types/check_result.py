"""Generated from Smithy shape ``com.amazonaws.evs#CheckResult``."""

from typing import Literal, TypeAlias, cast

CheckResult: TypeAlias = Literal[
    "PASSED",
    "FAILED",
    "UNKNOWN",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> CheckResult:
    return cast(CheckResult, data)
