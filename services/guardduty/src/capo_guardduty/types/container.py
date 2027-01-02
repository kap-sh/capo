"""Generated from Smithy shape ``com.amazonaws.guardduty#Container``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.security_context
    import capo_guardduty.types.string
    import capo_guardduty.types.volume_mounts


class Container(TypedDict, closed=True):
    container_runtime: NotRequired["capo_guardduty.types.string.String"]
    """<p>The container runtime (such as, Docker or containerd) used to run the container.</p>"""
    id: NotRequired["capo_guardduty.types.string.String"]
    """<p>Container ID.</p>"""
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Container name.</p>"""
    image: NotRequired["capo_guardduty.types.string.String"]
    """<p>Container image.</p>"""
    image_prefix: NotRequired["capo_guardduty.types.string.String"]
    """<p>Part of the image name before the last slash. For example, imagePrefix for public.ecr.aws/amazonlinux/amazonlinux:latest would be public.ecr.aws/amazonlinux. If the image name is relative and does not have a slash, this field is empty.</p>"""
    volume_mounts: NotRequired["capo_guardduty.types.volume_mounts.VolumeMounts"]
    """<p>Container volume mounts.</p>"""
    security_context: NotRequired[
        "capo_guardduty.types.security_context.SecurityContext"
    ]
    """<p>Container security context.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Container:
    out: Container = {}  # type: ignore[typeddict-item]
    if data.get("containerRuntime") is not None:
        out["container_runtime"] = data["containerRuntime"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("image") is not None:
        out["image"] = data["image"]
    if data.get("imagePrefix") is not None:
        out["image_prefix"] = data["imagePrefix"]
    if data.get("volumeMounts") is not None:
        import capo_guardduty.types.volume_mounts

        out["volume_mounts"] = capo_guardduty.types.volume_mounts._deserialize_json(
            data["volumeMounts"]
        )
    if data.get("securityContext") is not None:
        import capo_guardduty.types.security_context

        out["security_context"] = (
            capo_guardduty.types.security_context._deserialize_json(
                data["securityContext"]
            )
        )
    return out
