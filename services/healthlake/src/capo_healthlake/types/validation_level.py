"""Generated from Smithy shape ``com.amazonaws.healthlake#ValidationLevel``."""

from typing import Literal, TypeAlias, cast

"""The level of FHIR validation to apply."""
ValidationLevel: TypeAlias = Literal[
    "strict",
    "structure-only",
    "minimal",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ValidationLevel) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ValidationLevel:
    return cast(ValidationLevel, data)
