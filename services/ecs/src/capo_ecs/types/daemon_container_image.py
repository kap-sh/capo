"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonContainerImage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class DaemonContainerImage(TypedDict, closed=True):
    container_name: NotRequired["capo_ecs.types.string.String"]
    """<p>The name of the container.</p>"""
    image_digest: NotRequired["capo_ecs.types.string.String"]
    """<p>The container image digest.</p>"""
    image: NotRequired["capo_ecs.types.string.String"]
    """<p>The container image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonContainerImage:
    out: DaemonContainerImage = {}  # type: ignore[typeddict-item]
    if data.get("containerName") is not None:
        out["container_name"] = data["containerName"]
    if data.get("imageDigest") is not None:
        out["image_digest"] = data["imageDigest"]
    if data.get("image") is not None:
        out["image"] = data["image"]
    return out
