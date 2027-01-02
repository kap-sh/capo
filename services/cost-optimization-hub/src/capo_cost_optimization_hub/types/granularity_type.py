"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#GranularityType``."""

from typing import Literal, TypeAlias

"""<p>The time granularity for aggregating the cost efficiency metrics.</p>"""
GranularityType: TypeAlias = Literal[
    "Daily",
    "Monthly",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GranularityType) -> str:
    return value
