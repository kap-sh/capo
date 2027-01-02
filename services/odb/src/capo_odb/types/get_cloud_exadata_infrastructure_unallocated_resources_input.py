"""Generated from Smithy shape ``com.amazonaws.odb#GetCloudExadataInfrastructureUnallocatedResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id_or_arn
    import capo_odb.types.string_list


class GetCloudExadataInfrastructureUnallocatedResourcesInput(TypedDict, closed=True):
    cloud_exadata_infrastructure_id: "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    """<p>The unique identifier of the Cloud Exadata infrastructure for which to retrieve unallocated resources.</p>"""
    db_servers: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The database servers to include in the unallocated resources query.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: GetCloudExadataInfrastructureUnallocatedResourcesInput,
) -> dict:
    out: dict = {}
    out["cloudExadataInfrastructureId"] = value["cloud_exadata_infrastructure_id"]
    if "db_servers" in value:
        import capo_odb.types.string_list

        out["dbServers"] = capo_odb.types.string_list._serialize_aws_json_1_0(
            value["db_servers"]
        )
    return out
