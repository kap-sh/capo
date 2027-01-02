"""Generated from Smithy shape ``com.amazonaws.acm#FindingSeverity``."""

from typing import Literal, TypeAlias, cast

"""How severe a finding is. Values can be added; clients must accept values they do not know."""
FindingSeverity: TypeAlias = Literal[
    "CRITICAL",
    "HIGH",
    "MEDIUM",
    "LOW",
    "INFORMATIONAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FindingSeverity) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> FindingSeverity:
    return cast(FindingSeverity, data)
