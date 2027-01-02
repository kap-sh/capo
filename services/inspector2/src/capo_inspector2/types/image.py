"""Generated from Smithy shape ``com.amazonaws.inspector2#Image``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.image_tag_list
    import capo_inspector2.types.non_empty_string
    import capo_inspector2.types.platform


class Image(TypedDict, closed=True):
    repository_name: NotRequired[
        "capo_inspector2.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the repository the container image resides in.</p>"""
    registry: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The registry for the container image.</p>"""
    image_tags: NotRequired["capo_inspector2.types.image_tag_list.ImageTagList"]
    """<p>The image tags attached to the container image.</p>"""
    image_digest: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The image digest of the container image.</p>"""
    pushed_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The date and time the container image was pushed.</p>"""
    architecture: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The architecture of the container image.</p>"""
    author: NotRequired["str"]
    """<p>The author of the container image.</p>"""
    in_use_count: NotRequired["int"]
    """<p>The number of times the container image is in use.</p>"""
    last_in_use_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The last time the container image was in use.</p>"""
    platform: NotRequired["capo_inspector2.types.platform.Platform"]
    """<p>The platform of the container image.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Image:
    out: Image = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("registry") is not None:
        out["registry"] = data["registry"]
    if data.get("imageTags") is not None:
        import capo_inspector2.types.image_tag_list

        out["image_tags"] = capo_inspector2.types.image_tag_list._deserialize_json(
            data["imageTags"]
        )
    if data.get("imageDigest") is not None:
        out["image_digest"] = data["imageDigest"]
    if data.get("pushedAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["pushed_at"] = capo_inspector2.types.date_time_timestamp._deserialize_json(
            data["pushedAt"]
        )
    if data.get("architecture") is not None:
        out["architecture"] = data["architecture"]
    if data.get("author") is not None:
        out["author"] = data["author"]
    if data.get("inUseCount") is not None:
        out["in_use_count"] = data["inUseCount"]
    if data.get("lastInUseAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["last_in_use_at"] = (
            capo_inspector2.types.date_time_timestamp._deserialize_json(
                data["lastInUseAt"]
            )
        )
    if data.get("platform") is not None:
        out["platform"] = data["platform"]
    return out
