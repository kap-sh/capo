"""Generated from Smithy shape ``com.amazonaws.connect#PhoneNumberSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.phone_number_summary

PhoneNumberSummaryList: TypeAlias = list[
    "capo_connect.types.phone_number_summary.PhoneNumberSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberSummaryList:
    import capo_connect.types.phone_number_summary

    out: PhoneNumberSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.phone_number_summary._deserialize_json(item))
    return out
