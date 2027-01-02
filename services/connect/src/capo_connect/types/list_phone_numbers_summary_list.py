"""Generated from Smithy shape ``com.amazonaws.connect#ListPhoneNumbersSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.list_phone_numbers_summary

ListPhoneNumbersSummaryList: TypeAlias = list[
    "capo_connect.types.list_phone_numbers_summary.ListPhoneNumbersSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListPhoneNumbersSummaryList:
    import capo_connect.types.list_phone_numbers_summary

    out: ListPhoneNumbersSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.list_phone_numbers_summary._deserialize_json(item)
        )
    return out
