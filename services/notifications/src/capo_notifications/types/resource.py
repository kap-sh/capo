"""Generated from Smithy shape ``com.amazonaws.notifications#Resource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.arn
    import capo_notifications.types.tags
    import capo_notifications.types.url


class Resource(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The unique identifier for the resource.</p> <p>At least one id or ARN is required.</p>"""
    arn: NotRequired["capo_notifications.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the resource. At least one id or ARN is required.</p>"""
    detail_url: NotRequired["capo_notifications.types.url.Url"]
    """<p>The URL to the resource's detail page. If a detail page URL is unavailable, it is the URL to an informational page that describes the resource's type.</p>"""
    tags: NotRequired["capo_notifications.types.tags.Tags"]
    """<p>A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Resource:
    out: Resource = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("detailUrl") is not None:
        out["detail_url"] = data["detailUrl"]
    if data.get("tags") is not None:
        import capo_notifications.types.tags

        out["tags"] = capo_notifications.types.tags._deserialize_json(data["tags"])
    return out
