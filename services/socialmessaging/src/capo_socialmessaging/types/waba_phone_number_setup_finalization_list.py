"""Generated from Smithy shape ``com.amazonaws.socialmessaging#WabaPhoneNumberSetupFinalizationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.waba_phone_number_setup_finalization

WabaPhoneNumberSetupFinalizationList: TypeAlias = list[
    "capo_socialmessaging.types.waba_phone_number_setup_finalization.WabaPhoneNumberSetupFinalization"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WabaPhoneNumberSetupFinalizationList) -> list:
    import capo_socialmessaging.types.waba_phone_number_setup_finalization

    out: list = []
    for item in value:
        out.append(
            capo_socialmessaging.types.waba_phone_number_setup_finalization._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: WabaPhoneNumberSetupFinalizationList) -> list[Any]:
    import capo_socialmessaging.types.waba_phone_number_setup_finalization

    return [
        capo_socialmessaging.types.waba_phone_number_setup_finalization._redact_sensitive(
            item
        )
        for item in value
    ]
