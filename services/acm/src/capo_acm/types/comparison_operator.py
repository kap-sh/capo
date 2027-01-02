"""Generated from Smithy shape ``com.amazonaws.acm#ComparisonOperator``."""

from typing import Literal, TypeAlias

"""<p>The comparison operator to use for string filters. Valid values are <code>CONTAINS</code> and <code>EQUALS</code>.</p>"""
ComparisonOperator: TypeAlias = Literal[
    "CONTAINS",
    "EQUALS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComparisonOperator) -> str:
    return value
