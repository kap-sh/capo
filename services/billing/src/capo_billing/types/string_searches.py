"""Generated from Smithy shape ``com.amazonaws.billing#StringSearches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.string_search

StringSearches: TypeAlias = list["capo_billing.types.string_search.StringSearch"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StringSearches) -> list:
    import capo_billing.types.string_search

    out: list = []
    for item in value:
        out.append(capo_billing.types.string_search._serialize_aws_json_1_0(item))
    return out
