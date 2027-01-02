"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#Program``."""

from typing import Literal, TypeAlias, cast

Program: TypeAlias = Literal[
    "SOLUTION_PROVIDER",
    "DISTRIBUTION",
    "DISTRIBUTION_SELLER",
    "MANAGED_SERVICES_PROVIDER",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Program) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> Program:
    return cast(Program, data)
