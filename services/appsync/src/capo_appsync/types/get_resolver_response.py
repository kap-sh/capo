"""Generated from Smithy shape ``com.amazonaws.appsync#GetResolverResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.resolver


class GetResolverResponse(TypedDict, closed=True):
    resolver: NotRequired["capo_appsync.types.resolver.Resolver"]
    """<p>The <code>Resolver</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResolverResponse:
    out: GetResolverResponse = {}  # type: ignore[typeddict-item]
    if data.get("resolver") is not None:
        import capo_appsync.types.resolver

        out["resolver"] = capo_appsync.types.resolver._deserialize_json(
            data["resolver"]
        )
    return out
