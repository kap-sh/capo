"""Generated from Smithy shape ``com.amazonaws.appsync#ApiKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.api_key

ApiKeys: TypeAlias = list["capo_appsync.types.api_key.ApiKey"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiKeys:
    import capo_appsync.types.api_key

    out: ApiKeys = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.api_key._deserialize_json(item))
    return out
