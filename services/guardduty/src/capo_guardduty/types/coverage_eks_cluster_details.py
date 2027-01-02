"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageEksClusterDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.addon_details
    import capo_guardduty.types.long
    import capo_guardduty.types.management_type
    import capo_guardduty.types.string


class CoverageEksClusterDetails(TypedDict, closed=True):
    cluster_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Name of the EKS cluster.</p>"""
    covered_nodes: NotRequired["capo_guardduty.types.long.Long"]
    """<p>Represents the nodes within the EKS cluster that have a <code>HEALTHY</code> coverage status.</p>"""
    compatible_nodes: NotRequired["capo_guardduty.types.long.Long"]
    """<p>Represents all the nodes within the EKS cluster in your account.</p>"""
    addon_details: NotRequired["capo_guardduty.types.addon_details.AddonDetails"]
    """<p>Information about the installed EKS add-on.</p>"""
    management_type: NotRequired["capo_guardduty.types.management_type.ManagementType"]
    """<p>Indicates how the Amazon EKS add-on GuardDuty agent is managed for this EKS cluster.</p> <p> <code>AUTO_MANAGED</code> indicates GuardDuty deploys and manages updates for this resource.</p> <p> <code>MANUAL</code> indicates that you are responsible to deploy, update, and manage the Amazon EKS add-on GuardDuty agent for this resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoverageEksClusterDetails:
    out: CoverageEksClusterDetails = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("coveredNodes") is not None:
        out["covered_nodes"] = data["coveredNodes"]
    if data.get("compatibleNodes") is not None:
        out["compatible_nodes"] = data["compatibleNodes"]
    if data.get("addonDetails") is not None:
        import capo_guardduty.types.addon_details

        out["addon_details"] = capo_guardduty.types.addon_details._deserialize_json(
            data["addonDetails"]
        )
    if data.get("managementType") is not None:
        import capo_guardduty.types.management_type

        out["management_type"] = capo_guardduty.types.management_type._deserialize_json(
            data["managementType"]
        )
    return out
