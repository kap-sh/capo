"""Generated from Smithy shape ``com.amazonaws.glacier#ListTagsForVaultOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.tag_map


class ListTagsForVaultOutput(TypedDict, closed=True):
    tags: NotRequired["capo_glacier.types.tag_map.TagMap"]
    """<p>The tags attached to the vault. Each tag is composed of a key and a value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForVaultOutput:
    out: ListTagsForVaultOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_glacier.types.tag_map

        out["tags"] = capo_glacier.types.tag_map._deserialize_json(data["Tags"])
    return out
