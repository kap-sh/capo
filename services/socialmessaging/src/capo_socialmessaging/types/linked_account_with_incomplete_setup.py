"""Generated from Smithy shape ``com.amazonaws.socialmessaging#LinkedAccountWithIncompleteSetup``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_id_meta_data
    import capo_socialmessaging.types.whats_app_business_account_id

LinkedAccountWithIncompleteSetup: TypeAlias = dict[
    "capo_socialmessaging.types.whats_app_business_account_id.WhatsAppBusinessAccountId",
    "capo_socialmessaging.types.linked_whats_app_business_account_id_meta_data.LinkedWhatsAppBusinessAccountIdMetaData",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LinkedAccountWithIncompleteSetup:
    out: LinkedAccountWithIncompleteSetup = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_socialmessaging.types.linked_whats_app_business_account_id_meta_data

        out[key] = (
            capo_socialmessaging.types.linked_whats_app_business_account_id_meta_data._deserialize_json(
                value
            )
        )
    return out
