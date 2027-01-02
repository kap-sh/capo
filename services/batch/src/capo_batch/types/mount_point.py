"""Generated from Smithy shape ``com.amazonaws.batch#MountPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.boolean
    import capo_batch.types.string


class MountPoint(TypedDict, closed=True):
    container_path: NotRequired["capo_batch.types.string.String"]
    """<p>The path on the container where the host volume is mounted.</p>"""
    read_only: NotRequired["capo_batch.types.boolean.Boolean"]
    """<p>If this value is <code>true</code>, the container has read-only access to the volume. Otherwise, the container can write to the volume. The default value is <code>false</code>.</p>"""
    source_volume: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the volume to mount.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MountPoint) -> dict:
    out: dict = {}
    if "container_path" in value:
        out["containerPath"] = value["container_path"]
    if "read_only" in value:
        out["readOnly"] = value["read_only"]
    if "source_volume" in value:
        out["sourceVolume"] = value["source_volume"]
    return out


def _deserialize_json(data: dict) -> MountPoint:
    out: MountPoint = {}  # type: ignore[typeddict-item]
    if data.get("containerPath") is not None:
        out["container_path"] = data["containerPath"]
    if data.get("readOnly") is not None:
        out["read_only"] = data["readOnly"]
    if data.get("sourceVolume") is not None:
        out["source_volume"] = data["sourceVolume"]
    return out
