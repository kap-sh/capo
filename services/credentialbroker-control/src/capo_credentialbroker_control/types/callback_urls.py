"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CallbackUrls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.callback_url

CallbackUrls: TypeAlias = list[
    "capo_credentialbroker_control.types.callback_url.CallbackUrl"
]


# --- restJson1 ser/de ---
def serialize_json(value: CallbackUrls) -> list:
    return list(value)


def deserialize_json(data: list) -> CallbackUrls:
    return [item for item in data if item is not None]
