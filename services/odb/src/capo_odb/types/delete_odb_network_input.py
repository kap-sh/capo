"""Generated from Smithy shape ``com.amazonaws.odb#DeleteOdbNetworkInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id_or_arn


class DeleteOdbNetworkInput(TypedDict, closed=True):
    odb_network_id: "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    """<p>The unique identifier of the ODB network to delete.</p>"""
    delete_associated_resources: "bool"
    """<p>Specifies whether to delete associated OCI networking resources along with the ODB network.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteOdbNetworkInput) -> dict:
    out: dict = {}
    out["odbNetworkId"] = value["odb_network_id"]
    out["deleteAssociatedResources"] = value["delete_associated_resources"]
    return out
