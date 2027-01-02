"""Generated from Smithy shape ``com.amazonaws.odb#GetDbServerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id
    import capo_odb.types.resource_id_or_arn


class GetDbServerInput(TypedDict, closed=True):
    cloud_exadata_infrastructure_id: "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    """<p>The unique identifier of the Oracle Exadata infrastructure that contains the database server.</p>"""
    db_server_id: "capo_odb.types.resource_id.ResourceId"
    """<p>The unique identifier of the database server to retrieve information about.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetDbServerInput) -> dict:
    out: dict = {}
    out["cloudExadataInfrastructureId"] = value["cloud_exadata_infrastructure_id"]
    out["dbServerId"] = value["db_server_id"]
    return out
