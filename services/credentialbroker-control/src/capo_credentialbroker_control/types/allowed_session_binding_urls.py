"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AllowedSessionBindingUrls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.session_binding_url

AllowedSessionBindingUrls: TypeAlias = list[
    "capo_credentialbroker_control.types.session_binding_url.SessionBindingUrl"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedSessionBindingUrls) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowedSessionBindingUrls:
    return [item for item in data if item is not None]
