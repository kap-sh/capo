"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ProviderTypeFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.provider_type

ProviderTypeFilter: TypeAlias = list[
    "capo_credentialbroker_control.types.provider_type.ProviderType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderTypeFilter) -> list:
    import capo_credentialbroker_control.types.provider_type

    out: list = []
    for item in value:
        out.append(
            capo_credentialbroker_control.types.provider_type._serialize_json(item)
        )
    return out
