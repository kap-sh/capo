"""Generated from Smithy shape ``com.amazonaws.socialmessaging#LinkedWhatsAppBusinessAccountSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_summary

LinkedWhatsAppBusinessAccountSummaryList: TypeAlias = list[
    "capo_socialmessaging.types.linked_whats_app_business_account_summary.LinkedWhatsAppBusinessAccountSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LinkedWhatsAppBusinessAccountSummaryList:
    import capo_socialmessaging.types.linked_whats_app_business_account_summary

    out: LinkedWhatsAppBusinessAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_socialmessaging.types.linked_whats_app_business_account_summary._deserialize_json(
                item
            )
        )
    return out
