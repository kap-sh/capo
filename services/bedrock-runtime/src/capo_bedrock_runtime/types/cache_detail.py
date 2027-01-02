"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CacheDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.cache_ttl


class CacheDetail(TypedDict, closed=True):
    ttl: "capo_bedrock_runtime.types.cache_ttl.CacheTTL"
    """<p>TTL duration for these cached tokens</p>"""
    input_tokens: "int"
    """<p>Number of tokens written to cache with this TTL (cache creation tokens)</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CacheDetail:
    out: CacheDetail = {}  # type: ignore[typeddict-item]
    if data.get("ttl") is not None:
        import capo_bedrock_runtime.types.cache_ttl

        out["ttl"] = capo_bedrock_runtime.types.cache_ttl._deserialize_json(data["ttl"])
    else:
        import typing

        out["ttl"] = typing.cast("capo_bedrock_runtime.types.cache_ttl.CacheTTL", "")
    if data.get("inputTokens") is not None:
        out["input_tokens"] = data["inputTokens"]
    else:
        out["input_tokens"] = 0
    return out
