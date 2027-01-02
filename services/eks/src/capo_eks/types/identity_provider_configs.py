"""Generated from Smithy shape ``com.amazonaws.eks#IdentityProviderConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.identity_provider_config

IdentityProviderConfigs: TypeAlias = list[
    "capo_eks.types.identity_provider_config.IdentityProviderConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdentityProviderConfigs:
    import capo_eks.types.identity_provider_config

    out: IdentityProviderConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.identity_provider_config._deserialize_json(item))
    return out
