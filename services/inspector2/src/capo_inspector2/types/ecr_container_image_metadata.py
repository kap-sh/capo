"""Generated from Smithy shape ``com.amazonaws.inspector2#EcrContainerImageMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.tag_list


class EcrContainerImageMetadata(TypedDict, closed=True):
    tags: NotRequired["capo_inspector2.types.tag_list.TagList"]
    """<p>Tags associated with the Amazon ECR image metadata.</p>"""
    image_pulled_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The date an image was last pulled at.</p>"""
    last_in_use_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod.</p>"""
    in_use_count: NotRequired["int"]
    """<p>The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EcrContainerImageMetadata:
    out: EcrContainerImageMetadata = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_inspector2.types.tag_list

        out["tags"] = capo_inspector2.types.tag_list._deserialize_json(data["tags"])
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
