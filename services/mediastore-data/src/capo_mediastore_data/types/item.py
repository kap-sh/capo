"""Generated from Smithy shape ``com.amazonaws.mediastoredata#Item``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediastore_data.types.content_type
    import capo_mediastore_data.types.e_tag
    import capo_mediastore_data.types.item_name
    import capo_mediastore_data.types.item_type
    import capo_mediastore_data.types.non_negative_long
    import capo_mediastore_data.types.time_stamp


class Item(TypedDict, closed=True):
    name: NotRequired["capo_mediastore_data.types.item_name.ItemName"]
    """<p>The name of the item.</p>"""
    type: NotRequired["capo_mediastore_data.types.item_type.ItemType"]
    """<p>The item type (folder or object).</p>"""
    e_tag: NotRequired["capo_mediastore_data.types.e_tag.ETag"]
    """<p>The ETag that represents a unique instance of the item.</p>"""
    last_modified: NotRequired["capo_mediastore_data.types.time_stamp.TimeStamp"]
    """<p>The date and time that the item was last modified.</p>"""
    content_type: NotRequired["capo_mediastore_data.types.content_type.ContentType"]
    """<p>The content type of the item.</p>"""
    content_length: NotRequired[
        "capo_mediastore_data.types.non_negative_long.NonNegativeLong"
    ]
    """<p>The length of the item in bytes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Item:
    out: Item = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_mediastore_data.types.item_type

        out["type"] = capo_mediastore_data.types.item_type._deserialize_json(
            data["Type"]
        )
    if data.get("ETag") is not None:
        out["e_tag"] = data["ETag"]
    if data.get("LastModified") is not None:
        import capo_mediastore_data.types.time_stamp

        out["last_modified"] = capo_mediastore_data.types.time_stamp._deserialize_json(
            data["LastModified"]
        )
    if data.get("ContentType") is not None:
        out["content_type"] = data["ContentType"]
    if data.get("ContentLength") is not None:
        out["content_length"] = data["ContentLength"]
    return out
