"""Generated from Smithy shape ``com.amazonaws.lightsail#AttachDiskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.non_empty_string
    import capo_lightsail.types.resource_name


class AttachDiskRequest(TypedDict, closed=True):
    disk_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The unique Lightsail disk name (<code>my-disk</code>).</p>"""
    instance_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the Lightsail instance where you want to utilize the storage disk.</p>"""
    disk_path: "capo_lightsail.types.non_empty_string.NonEmptyString"
    """<p>The disk path to expose to the instance (<code>/dev/xvdf</code>).</p>"""
    auto_mounting: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>A Boolean value used to determine the automatic mounting of a storage volume to a virtual computer. The default value is <code>False</code>.</p> <important> <p>This value only applies to Lightsail for Research resources.</p> </important>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttachDiskRequest) -> dict:
    out: dict = {}
    out["diskName"] = value["disk_name"]
    out["instanceName"] = value["instance_name"]
    out["diskPath"] = value["disk_path"]
    if "auto_mounting" in value:
        out["autoMounting"] = value["auto_mounting"]
    return out
