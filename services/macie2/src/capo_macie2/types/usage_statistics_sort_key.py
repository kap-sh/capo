"""Generated from Smithy shape ``com.amazonaws.macie2#UsageStatisticsSortKey``."""

from typing import Literal, TypeAlias

"""<p>The field to use to sort the results of a query for Amazon Macie account quotas and usage data. Valid values are:</p>"""
UsageStatisticsSortKey: TypeAlias = Literal[
    "accountId",
    "total",
    "serviceLimitValue",
    "freeTrialStartDate",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UsageStatisticsSortKey) -> str:
    return value
