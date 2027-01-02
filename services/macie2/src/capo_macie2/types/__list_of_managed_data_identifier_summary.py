"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfManagedDataIdentifierSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.managed_data_identifier_summary

__listOfManagedDataIdentifierSummary: TypeAlias = list[
    "capo_macie2.types.managed_data_identifier_summary.ManagedDataIdentifierSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfManagedDataIdentifierSummary:
    import capo_macie2.types.managed_data_identifier_summary

    out: __listOfManagedDataIdentifierSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_macie2.types.managed_data_identifier_summary._deserialize_json(item)
        )
    return out
