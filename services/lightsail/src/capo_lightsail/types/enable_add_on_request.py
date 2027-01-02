"""Generated from Smithy shape ``com.amazonaws.lightsail#EnableAddOnRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.add_on_request
    import capo_lightsail.types.resource_name


class EnableAddOnRequest(TypedDict, closed=True):
    resource_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the source resource for which to enable or modify the add-on.</p>"""
    add_on_request: "capo_lightsail.types.add_on_request.AddOnRequest"
    """<p>An array of strings representing the add-on to enable or modify.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EnableAddOnRequest) -> dict:
    out: dict = {}
    out["resourceName"] = value["resource_name"]
    import capo_lightsail.types.add_on_request

    out["addOnRequest"] = capo_lightsail.types.add_on_request._serialize_aws_json_1_1(
        value["add_on_request"]
    )
    return out
