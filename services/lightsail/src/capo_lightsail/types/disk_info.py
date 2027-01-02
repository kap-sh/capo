"""Generated from Smithy shape ``com.amazonaws.lightsail#DiskInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.integer
    import capo_lightsail.types.non_empty_string
    import capo_lightsail.types.string


class DiskInfo(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.string.string"]
    """<p>The disk name.</p>"""
    path: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The disk path.</p>"""
    size_in_gb: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>The size of the disk in GB (<code>32</code>).</p>"""
    is_system_disk: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>A Boolean value indicating whether this disk is a system disk (has an operating system loaded on it).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DiskInfo:
    out: DiskInfo = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("path") is not None:
        out["path"] = data["path"]
    if data.get("sizeInGb") is not None:
        out["size_in_gb"] = data["sizeInGb"]
    if data.get("isSystemDisk") is not None:
        out["is_system_disk"] = data["isSystemDisk"]
    return out
