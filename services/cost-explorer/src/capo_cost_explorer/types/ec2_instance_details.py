"""Generated from Smithy shape ``com.amazonaws.costexplorer#EC2InstanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_boolean
    import capo_cost_explorer.types.generic_string


class EC2InstanceDetails(TypedDict, closed=True):
    family: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The instance family of the recommended reservation.</p>"""
    instance_type: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The type of instance that Amazon Web Services recommends.</p>"""
    region: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The Amazon Web Services Region of the recommended reservation.</p>"""
    availability_zone: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The Availability Zone of the recommended reservation.</p>"""
    platform: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The platform of the recommended reservation. The platform is the specific combination of operating system, license model, and software on an instance.</p>"""
    tenancy: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>Determines whether the recommended reservation is dedicated or shared.</p>"""
    current_generation: "capo_cost_explorer.types.generic_boolean.GenericBoolean"
    """<p>Determines whether the recommendation is for a current-generation instance. </p>"""
    size_flex_eligible: "capo_cost_explorer.types.generic_boolean.GenericBoolean"
    """<p>Determines whether the recommended reservation is size flexible.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EC2InstanceDetails:
    out: EC2InstanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("Family") is not None:
        out["family"] = data["Family"]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("Platform") is not None:
        out["platform"] = data["Platform"]
    if data.get("Tenancy") is not None:
        out["tenancy"] = data["Tenancy"]
    if data.get("CurrentGeneration") is not None:
        out["current_generation"] = data["CurrentGeneration"]
    else:
        out["current_generation"] = False
    if data.get("SizeFlexEligible") is not None:
        out["size_flex_eligible"] = data["SizeFlexEligible"]
    else:
        out["size_flex_eligible"] = False
    return out
