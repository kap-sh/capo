"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterInstancePlacement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_availability_zone
    import capo_sagemaker.types.cluster_availability_zone_id


class ClusterInstancePlacement(TypedDict, closed=True):
    availability_zone: NotRequired[
        "capo_sagemaker.types.cluster_availability_zone.ClusterAvailabilityZone"
    ]
    """<p>The Availability Zone where the node in the SageMaker HyperPod cluster is launched.</p>"""
    availability_zone_id: NotRequired[
        "capo_sagemaker.types.cluster_availability_zone_id.ClusterAvailabilityZoneId"
    ]
    """<p>The unique identifier (ID) of the Availability Zone where the node in the SageMaker HyperPod cluster is launched.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterInstancePlacement:
    out: ClusterInstancePlacement = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    return out
