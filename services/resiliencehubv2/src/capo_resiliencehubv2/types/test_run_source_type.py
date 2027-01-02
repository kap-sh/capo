"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestRunSourceType``."""

from typing import Literal, TypeAlias

"""<p>The type of a test run monitoring-source snapshot.</p>"""
TestRunSourceType: TypeAlias = Literal[
    "SUCCESS_CRITERIA",
    "OBSERVABILITY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestRunSourceType) -> str:
    return value
