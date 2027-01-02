"""Generated from Smithy shape ``com.amazonaws.lightsail#GetInstanceStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name


class GetInstanceStateRequest(TypedDict, closed=True):
    instance_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the instance to get state information about.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetInstanceStateRequest) -> dict:
    out: dict = {}
    out["instanceName"] = value["instance_name"]
    return out
