"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessRuleOperator``."""

from typing import Literal, TypeAlias, cast

AccessRuleOperator: TypeAlias = Literal[
    "EQUALS",
    "CONTAINS",
    "BEGINS_WITH",
    "ENDS_WITH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessRuleOperator) -> str:
    return value


def _deserialize_json(data: str) -> AccessRuleOperator:
    return cast(AccessRuleOperator, data)
