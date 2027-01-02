"""Generated from Smithy shape ``com.amazonaws.sesv2#AdditionalContactEmailAddresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.additional_contact_email_address

AdditionalContactEmailAddresses: TypeAlias = list[
    "capo_sesv2.types.additional_contact_email_address.AdditionalContactEmailAddress"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AdditionalContactEmailAddresses) -> list:
    return list(value)


def _deserialize_json(data: list) -> AdditionalContactEmailAddresses:
    return [item for item in data if item is not None]
