"""Generated from Smithy shape ``com.amazonaws.keyspaces#ReplicaSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.auto_scaling_settings
    import capo_keyspaces.types.capacity_units
    import capo_keyspaces.types.region


class ReplicaSpecification(TypedDict, closed=True):
    region: "capo_keyspaces.types.region.region"
    """<p>The Amazon Web Services Region.</p>"""
    read_capacity_units: NotRequired[
        "capo_keyspaces.types.capacity_units.CapacityUnits"
    ]
    """<p>The provisioned read capacity units for the multi-Region table in the specified Amazon Web Services Region.</p>"""
    read_capacity_auto_scaling: NotRequired[
        "capo_keyspaces.types.auto_scaling_settings.AutoScalingSettings"
    ]
    """<p>The read capacity auto scaling settings for the multi-Region table in the specified Amazon Web Services Region.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplicaSpecification) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    if "read_capacity_units" in value:
        out["readCapacityUnits"] = value["read_capacity_units"]
    if "read_capacity_auto_scaling" in value:
        import capo_keyspaces.types.auto_scaling_settings

        out["readCapacityAutoScaling"] = (
            capo_keyspaces.types.auto_scaling_settings._serialize_aws_json_1_0(
                value["read_capacity_auto_scaling"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReplicaSpecification) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    if "read_capacity_units" in value:
        out["readCapacityUnits"] = value["read_capacity_units"]
    if "read_capacity_auto_scaling" in value:
        import capo_keyspaces.types.auto_scaling_settings

        out["readCapacityAutoScaling"] = (
            capo_keyspaces.types.auto_scaling_settings._serialize_cbor(
                value["read_capacity_auto_scaling"]
            )
        )
    return out
