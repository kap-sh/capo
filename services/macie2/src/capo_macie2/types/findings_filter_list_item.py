"""Generated from Smithy shape ``com.amazonaws.macie2#FindingsFilterListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.findings_filter_action
    import capo_macie2.types.tag_map


class FindingsFilterListItem(TypedDict, closed=True):
    action: NotRequired["capo_macie2.types.findings_filter_action.FindingsFilterAction"]
    """<p>The action that's performed on findings that match the filter criteria. Possible values are: ARCHIVE, suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings.</p>"""
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the filter.</p>"""
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the filter.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom name of the filter.</p>"""
    tags: NotRequired["capo_macie2.types.tag_map.TagMap"]
    """<p>A map of key-value pairs that specifies which tags (keys and values) are associated with the filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingsFilterListItem:
    out: FindingsFilterListItem = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_macie2.types.findings_filter_action

        out["action"] = capo_macie2.types.findings_filter_action._deserialize_json(
            data["action"]
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("tags") is not None:
        import capo_macie2.types.tag_map

        out["tags"] = capo_macie2.types.tag_map._deserialize_json(data["tags"])
    return out
