"""Generated from Smithy shape ``com.amazonaws.odb#GetCloudExadataInfrastructureUnallocatedResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.cloud_exadata_infrastructure_unallocated_resources


class GetCloudExadataInfrastructureUnallocatedResourcesOutput(TypedDict, closed=True):
    cloud_exadata_infrastructure_unallocated_resources: NotRequired[
        "capo_odb.types.cloud_exadata_infrastructure_unallocated_resources.CloudExadataInfrastructureUnallocatedResources"
    ]
    """<p>Details about the unallocated resources in the specified Cloud Exadata infrastructure.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> GetCloudExadataInfrastructureUnallocatedResourcesOutput:
    out: GetCloudExadataInfrastructureUnallocatedResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("cloudExadataInfrastructureUnallocatedResources") is not None:
        import capo_odb.types.cloud_exadata_infrastructure_unallocated_resources

        out["cloud_exadata_infrastructure_unallocated_resources"] = (
            capo_odb.types.cloud_exadata_infrastructure_unallocated_resources._deserialize_aws_json_1_0(
                data["cloudExadataInfrastructureUnallocatedResources"]
            )
        )
    return out
