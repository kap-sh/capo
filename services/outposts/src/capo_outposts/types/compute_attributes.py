"""Generated from Smithy shape ``com.amazonaws.outposts#ComputeAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.asset_instance_capacity_list
    import capo_outposts.types.compute_asset_state
    import capo_outposts.types.host_id
    import capo_outposts.types.instance_families
    import capo_outposts.types.vcpu_count


class ComputeAttributes(TypedDict, closed=True):
    host_id: NotRequired["capo_outposts.types.host_id.HostId"]
    """<p> The host ID of the Dedicated Host on the asset. </p>"""
    state: NotRequired["capo_outposts.types.compute_asset_state.ComputeAssetState"]
    """<p>The state.</p> <ul> <li> <p>ACTIVE - The asset is available and can provide capacity for new compute resources.</p> </li> <li> <p>ISOLATED - The asset is undergoing maintenance and can't provide capacity for new compute resources. Existing compute resources on the asset are not affected.</p> </li> <li> <p>RETIRING - The underlying hardware for the asset is degraded. Capacity for new compute resources is reduced. Amazon Web Services sends notifications for resources that must be stopped before the asset can be replaced.</p> </li> <li> <p>INSTALLING - The asset is being installed and can't yet provide capacity for new compute resources.</p> </li> </ul>"""
    instance_families: NotRequired[
        "capo_outposts.types.instance_families.InstanceFamilies"
    ]
    """<p>A list of the names of instance families that are currently associated with a given asset.</p>"""
    instance_type_capacities: NotRequired[
        "capo_outposts.types.asset_instance_capacity_list.AssetInstanceCapacityList"
    ]
    """<p>The instance type capacities configured for this asset. This can be changed through a capacity task.</p>"""
    max_vcpus: NotRequired["capo_outposts.types.vcpu_count.VCPUCount"]
    """<p>The maximum number of vCPUs possible for the specified asset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComputeAttributes:
    out: ComputeAttributes = {}  # type: ignore[typeddict-item]
    if data.get("HostId") is not None:
        out["host_id"] = data["HostId"]
    if data.get("State") is not None:
        import capo_outposts.types.compute_asset_state

        out["state"] = capo_outposts.types.compute_asset_state._deserialize_json(
            data["State"]
        )
    if data.get("InstanceFamilies") is not None:
        import capo_outposts.types.instance_families

        out["instance_families"] = (
            capo_outposts.types.instance_families._deserialize_json(
                data["InstanceFamilies"]
            )
        )
    if data.get("InstanceTypeCapacities") is not None:
        import capo_outposts.types.asset_instance_capacity_list

        out["instance_type_capacities"] = (
            capo_outposts.types.asset_instance_capacity_list._deserialize_json(
                data["InstanceTypeCapacities"]
            )
        )
    if data.get("MaxVcpus") is not None:
        out["max_vcpus"] = data["MaxVcpus"]
    return out
