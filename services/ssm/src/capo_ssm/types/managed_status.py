"""Generated from Smithy shape ``com.amazonaws.ssm#ManagedStatus``."""

from typing import Literal, TypeAlias, cast

ManagedStatus: TypeAlias = Literal[
    "All",
    "Managed",
    "Unmanaged",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ManagedStatus:
    return cast(ManagedStatus, data)
