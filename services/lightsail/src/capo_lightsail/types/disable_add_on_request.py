"""Generated from Smithy shape ``com.amazonaws.lightsail#DisableAddOnRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.add_on_type
    import capo_lightsail.types.resource_name


class DisableAddOnRequest(TypedDict, closed=True):
    add_on_type: "capo_lightsail.types.add_on_type.AddOnType"
    """<p>The add-on type to disable.</p>"""
    resource_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the source resource for which to disable the add-on.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisableAddOnRequest) -> dict:
    out: dict = {}
    import capo_lightsail.types.add_on_type

    out["addOnType"] = capo_lightsail.types.add_on_type._serialize_aws_json_1_1(
        value["add_on_type"]
    )
    out["resourceName"] = value["resource_name"]
    return out
