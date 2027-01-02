"""Generated from Smithy shape ``com.amazonaws.appsync#UpdateApiCacheResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.api_cache


class UpdateApiCacheResponse(TypedDict, closed=True):
    api_cache: NotRequired["capo_appsync.types.api_cache.ApiCache"]
    """<p>The <code>ApiCache</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateApiCacheResponse:
    out: UpdateApiCacheResponse = {}  # type: ignore[typeddict-item]
    if data.get("apiCache") is not None:
        import capo_appsync.types.api_cache

        out["api_cache"] = capo_appsync.types.api_cache._deserialize_json(
            data["apiCache"]
        )
    return out
