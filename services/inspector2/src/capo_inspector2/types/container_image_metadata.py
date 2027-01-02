"""Generated from Smithy shape ``com.amazonaws.inspector2#ContainerImageMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.tag_list


class ContainerImageMetadata(TypedDict, closed=True):
    image_tags: NotRequired["capo_inspector2.types.tag_list.TagList"]
    """<p>The tags attached to the container image.</p>"""
    image_pulled_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The date and time the container image was pulled.</p>"""
    last_in_use_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The last time the container image was in use.</p>"""
    in_use_count: NotRequired["int"]
    """<p>The number of times the container image is in use.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContainerImageMetadata:
    out: ContainerImageMetadata = {}  # type: ignore[typeddict-item]
    if data.get("imageTags") is not None:
        import capo_inspector2.types.tag_list

        out["image_tags"] = capo_inspector2.types.tag_list._deserialize_json(
            data["imageTags"]
        )
    if data.get("imagePulledAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["image_pulled_at"] = (
            capo_inspector2.types.date_time_timestamp._deserialize_json(
                data["imagePulledAt"]
            )
        )
    if data.get("lastInUseAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["last_in_use_at"] = (
            capo_inspector2.types.date_time_timestamp._deserialize_json(
                data["lastInUseAt"]
            )
        )
    if data.get("inUseCount") is not None:
        out["in_use_count"] = data["inUseCount"]
    return out
