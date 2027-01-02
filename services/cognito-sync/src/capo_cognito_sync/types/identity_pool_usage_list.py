"""Generated from Smithy shape ``com.amazonaws.cognitosync#IdentityPoolUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_sync.types.identity_pool_usage

IdentityPoolUsageList: TypeAlias = list[
    "capo_cognito_sync.types.identity_pool_usage.IdentityPoolUsage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdentityPoolUsageList:
    import capo_cognito_sync.types.identity_pool_usage

    out: IdentityPoolUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cognito_sync.types.identity_pool_usage._deserialize_json(item))
    return out
