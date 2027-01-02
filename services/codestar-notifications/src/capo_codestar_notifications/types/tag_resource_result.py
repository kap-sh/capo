"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#TagResourceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.tags


class TagResourceResult(TypedDict, closed=True):
    tags: NotRequired["capo_codestar_notifications.types.tags.Tags"]
    """<p>The list of tags associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TagResourceResult:
    out: TagResourceResult = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_codestar_notifications.types.tags

        out["tags"] = capo_codestar_notifications.types.tags._deserialize_json(
            data["Tags"]
        )
    return out
