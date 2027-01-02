"""Generated from Smithy shape ``com.amazonaws.connect#EmailAddressMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_address_summary

EmailAddressMetadataList: TypeAlias = list[
    "capo_connect.types.email_address_summary.EmailAddressSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EmailAddressMetadataList:
    import capo_connect.types.email_address_summary

    out: EmailAddressMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.email_address_summary._deserialize_json(item))
    return out
