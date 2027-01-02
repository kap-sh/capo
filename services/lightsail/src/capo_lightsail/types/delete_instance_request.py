"""Generated from Smithy shape ``com.amazonaws.lightsail#DeleteInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.resource_name


class DeleteInstanceRequest(TypedDict, closed=True):
    instance_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the instance to delete.</p>"""
    force_delete_add_ons: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>A Boolean value to indicate whether to delete all add-ons for the instance.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteInstanceRequest) -> dict:
    out: dict = {}
    out["instanceName"] = value["instance_name"]
    if "force_delete_add_ons" in value:
        out["forceDeleteAddOns"] = value["force_delete_add_ons"]
    return out
