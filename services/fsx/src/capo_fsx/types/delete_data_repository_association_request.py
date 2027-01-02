"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteDataRepositoryAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.data_repository_association_id
    import capo_fsx.types.delete_data_in_file_system


class DeleteDataRepositoryAssociationRequest(TypedDict, closed=True):
    association_id: NotRequired[
        "capo_fsx.types.data_repository_association_id.DataRepositoryAssociationId"
    ]
    """<p>The ID of the data repository association that you want to delete.</p>"""
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    delete_data_in_file_system: NotRequired[
        "capo_fsx.types.delete_data_in_file_system.DeleteDataInFileSystem"
    ]
    """<p>Set to <code>true</code> to delete the data in the file system that corresponds to the data repository association.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteDataRepositoryAssociationRequest) -> dict:
    out: dict = {}
    if "association_id" in value:
        out["AssociationId"] = value["association_id"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "delete_data_in_file_system" in value:
        out["DeleteDataInFileSystem"] = value["delete_data_in_file_system"]
    return out
