"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#ListTagsForResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.tags


class ListTagsForResourcesResponse(TypedDict, closed=True):
    tags: NotRequired["capo_route53_recovery_readiness.types.tags.Tags"]
    """<p></p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourcesResponse:
    out: ListTagsForResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_route53_recovery_readiness.types.tags

        out["tags"] = capo_route53_recovery_readiness.types.tags._deserialize_json(
            data["tags"]
        )
    return out
