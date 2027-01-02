"""Generated from Smithy shape ``com.amazonaws.macie2#FindingStatisticsSortAttributeName``."""

from typing import Literal, TypeAlias

"""<p>The grouping to sort the results by. Valid values are:</p>"""
FindingStatisticsSortAttributeName: TypeAlias = Literal[
    "groupKey",
    "count",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FindingStatisticsSortAttributeName) -> str:
    return value
