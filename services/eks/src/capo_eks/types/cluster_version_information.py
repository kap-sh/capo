"""Generated from Smithy shape ``com.amazonaws.eks#ClusterVersionInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boolean
    import capo_eks.types.cluster_version_status
    import capo_eks.types.control_plane_config_info
    import capo_eks.types.control_plane_scaling_tier_list
    import capo_eks.types.string
    import capo_eks.types.timestamp
    import capo_eks.types.version_status


class ClusterVersionInformation(TypedDict, closed=True):
    cluster_version: NotRequired["capo_eks.types.string.String"]
    """<p>The Kubernetes version for the cluster.</p>"""
    cluster_type: NotRequired["capo_eks.types.string.String"]
    """<p>The type of cluster this version is for.</p>"""
    default_platform_version: NotRequired["capo_eks.types.string.String"]
    """<p>Default platform version for this Kubernetes version.</p>"""
    default_version: "capo_eks.types.boolean.Boolean"
    """<p>Indicates if this is a default version.</p>"""
    release_date: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The release date of this cluster version.</p>"""
    end_of_standard_support_date: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>Date when standard support ends for this version.</p>"""
    end_of_extended_support_date: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>Date when extended support ends for this version.</p>"""
    status: NotRequired["capo_eks.types.cluster_version_status.ClusterVersionStatus"]
    """<important> <p>This field is deprecated. Use <code>versionStatus</code> instead, as that field matches for input and output of this action.</p> </important> <p>Current status of this cluster version.</p>"""
    version_status: NotRequired["capo_eks.types.version_status.VersionStatus"]
    """<p>Current status of this cluster version.</p>"""
    kubernetes_patch_version: NotRequired["capo_eks.types.string.String"]
    """<p>The patch version of Kubernetes for this cluster version.</p>"""
    control_plane_scaling_tiers: NotRequired[
        "capo_eks.types.control_plane_scaling_tier_list.ControlPlaneScalingTierList"
    ]
    """<p>The available provisioned control plane scaling tiers and their capabilities for this Kubernetes version.</p>"""
    control_plane_component_config: NotRequired[
        "capo_eks.types.control_plane_config_info.ControlPlaneConfigInfo"
    ]
    """<p>The default control plane component configuration and constraints for this Kubernetes version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterVersionInformation:
    out: ClusterVersionInformation = {}  # type: ignore[typeddict-item]
    if data.get("clusterVersion") is not None:
        out["cluster_version"] = data["clusterVersion"]
    if data.get("clusterType") is not None:
        out["cluster_type"] = data["clusterType"]
    if data.get("defaultPlatformVersion") is not None:
        out["default_platform_version"] = data["defaultPlatformVersion"]
    if data.get("defaultVersion") is not None:
        out["default_version"] = data["defaultVersion"]
    else:
        out["default_version"] = False
    if data.get("releaseDate") is not None:
        import capo_eks.types.timestamp

        out["release_date"] = capo_eks.types.timestamp._deserialize_json(
            data["releaseDate"]
        )
    if data.get("endOfStandardSupportDate") is not None:
        import capo_eks.types.timestamp

        out["end_of_standard_support_date"] = (
            capo_eks.types.timestamp._deserialize_json(data["endOfStandardSupportDate"])
        )
    if data.get("endOfExtendedSupportDate") is not None:
        import capo_eks.types.timestamp

        out["end_of_extended_support_date"] = (
            capo_eks.types.timestamp._deserialize_json(data["endOfExtendedSupportDate"])
        )
    if data.get("status") is not None:
        import capo_eks.types.cluster_version_status

        out["status"] = capo_eks.types.cluster_version_status._deserialize_json(
            data["status"]
        )
    if data.get("versionStatus") is not None:
        import capo_eks.types.version_status

        out["version_status"] = capo_eks.types.version_status._deserialize_json(
            data["versionStatus"]
        )
    if data.get("kubernetesPatchVersion") is not None:
        out["kubernetes_patch_version"] = data["kubernetesPatchVersion"]
    if data.get("controlPlaneScalingTiers") is not None:
        import capo_eks.types.control_plane_scaling_tier_list

        out["control_plane_scaling_tiers"] = (
            capo_eks.types.control_plane_scaling_tier_list._deserialize_json(
                data["controlPlaneScalingTiers"]
            )
        )
    if data.get("controlPlaneComponentConfig") is not None:
        import capo_eks.types.control_plane_config_info

        out["control_plane_component_config"] = (
            capo_eks.types.control_plane_config_info._deserialize_json(
                data["controlPlaneComponentConfig"]
            )
        )
    return out
