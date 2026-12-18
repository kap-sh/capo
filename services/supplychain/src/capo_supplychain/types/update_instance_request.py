"""Generated from Smithy shape ``com.amazonaws.supplychain#UpdateInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.instance_description
    import capo_supplychain.types.instance_name
    import capo_supplychain.types.uuid


class UpdateInstanceRequest(TypedDict, closed=True):
    instance_id: "capo_supplychain.types.uuid.UUID"
    """<p>The AWS Supply Chain instance identifier.</p>"""
    instance_name: NotRequired["capo_supplychain.types.instance_name.InstanceName"]
    """<p>The AWS Supply Chain instance name.</p>"""
    instance_description: NotRequired[
        "capo_supplychain.types.instance_description.InstanceDescription"
    ]
    """<p>The AWS Supply Chain instance description.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateInstanceRequest) -> dict:
    out: dict = {}
    if "instance_name" in value:
        out["instanceName"] = value["instance_name"]
    if "instance_description" in value:
        out["instanceDescription"] = value["instance_description"]
    return out


def deserialize_json(data: dict) -> UpdateInstanceRequest:
    out: UpdateInstanceRequest = {}  # type: ignore[typeddict-item]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    else:
        out["instance_id"] = ""
    if data.get("instanceName") is not None:
        out["instance_name"] = data["instanceName"]
    if data.get("instanceDescription") is not None:
        out["instance_description"] = data["instanceDescription"]
    return out
