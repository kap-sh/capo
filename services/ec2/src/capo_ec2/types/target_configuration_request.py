"""Generated from Smithy shape ``com.amazonaws.ec2#TargetConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.reserved_instances_offering_id


class TargetConfigurationRequest(TypedDict, closed=True):
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances the Convertible Reserved Instance offering can be applied to. This parameter is reserved and cannot be specified in a request</p>"""
    offering_id: NotRequired[
        "capo_ec2.types.reserved_instances_offering_id.ReservedInstancesOfferingId"
    ]
    """<p>The Convertible Reserved Instance offering ID.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TargetConfigurationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "instance_count" in value:
        pairs.append((f"{key_prefix}InstanceCount", str(value["instance_count"])))
    if "offering_id" in value:
        pairs.append((f"{key_prefix}OfferingId", str(value["offering_id"])))
