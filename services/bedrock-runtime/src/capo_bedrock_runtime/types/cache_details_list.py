"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CacheDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.cache_detail

CacheDetailsList: TypeAlias = list[
    "capo_bedrock_runtime.types.cache_detail.CacheDetail"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CacheDetailsList:
    import capo_bedrock_runtime.types.cache_detail

    out: CacheDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_runtime.types.cache_detail.deserialize_json(item))
    return out
