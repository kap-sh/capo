"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteDataRepositoryAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_association_id
    import capo_fsx.types.data_repository_lifecycle
    import capo_fsx.types.delete_data_in_file_system


class DeleteDataRepositoryAssociationResponse(TypedDict, closed=True):
    association_id: NotRequired[
        "capo_fsx.types.data_repository_association_id.DataRepositoryAssociationId"
    ]
    """<p>The ID of the data repository association being deleted.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.data_repository_lifecycle.DataRepositoryLifecycle"
    ]
    """<p>Describes the lifecycle state of the data repository association being deleted.</p>"""
    delete_data_in_file_system: NotRequired[
        "capo_fsx.types.delete_data_in_file_system.DeleteDataInFileSystem"
    ]
    """<p>Indicates whether data in the file system that corresponds to the data repository association is being deleted. Default is <code>false</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteDataRepositoryAssociationResponse:
    out: DeleteDataRepositoryAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociationId") is not None:
        out["association_id"] = data["AssociationId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.data_repository_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.data_repository_lifecycle._deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("DeleteDataInFileSystem") is not None:
        out["delete_data_in_file_system"] = data["DeleteDataInFileSystem"]
    return out
