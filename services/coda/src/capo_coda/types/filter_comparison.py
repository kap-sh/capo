"""Generated from Smithy shape ``com.amazonaws.coda#FilterComparison``."""

from typing import Literal, TypeAlias

"""<p>The comparison that a list filter applies between its value and the attribute that it filters on. Each filter states the comparisons that it accepts. If a condition uses any other comparison, the request fails.</p>"""
FilterComparison: TypeAlias = Literal[
    "EQUALS",
    "CONTAINS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterComparison) -> str:
    return value
