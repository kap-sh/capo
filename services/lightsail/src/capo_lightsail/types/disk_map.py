"""Generated from Smithy shape ``com.amazonaws.lightsail#DiskMap``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.non_empty_string
    import capo_lightsail.types.resource_name


class DiskMap(TypedDict, closed=True):
    original_disk_path: NotRequired[
        "capo_lightsail.types.non_empty_string.NonEmptyString"
    ]
    """<p>The original disk path exposed to the instance (for example, <code>/dev/sdh</code>).</p>"""
    new_disk_name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The new disk name (<code>my-new-disk</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DiskMap) -> dict:
    out: dict = {}
    if "original_disk_path" in value:
        out["originalDiskPath"] = value["original_disk_path"]
    if "new_disk_name" in value:
        out["newDiskName"] = value["new_disk_name"]
    return out
