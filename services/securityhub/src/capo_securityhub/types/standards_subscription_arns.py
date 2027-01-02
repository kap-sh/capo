"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsSubscriptionArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string

StandardsSubscriptionArns: TypeAlias = list[
    "capo_securityhub.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StandardsSubscriptionArns) -> list:
    return list(value)
