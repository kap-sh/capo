"""Generated from Smithy shape ``com.amazonaws.redshift#BatchDeleteClusterSnapshotsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.batch_snapshot_operation_error_list
    import capo_redshift.types.snapshot_identifier_list


class BatchDeleteClusterSnapshotsResult(TypedDict, closed=True):
    resources: NotRequired[
        "capo_redshift.types.snapshot_identifier_list.SnapshotIdentifierList"
    ]
    """<p>A list of the snapshot identifiers that were deleted. </p>"""
    errors: NotRequired[
        "capo_redshift.types.batch_snapshot_operation_error_list.BatchSnapshotOperationErrorList"
    ]
    """<p>A list of any errors returned.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> BatchDeleteClusterSnapshotsResult:
    out: BatchDeleteClusterSnapshotsResult = {}  # type: ignore[typeddict-item]
    child_resources = el.find("Resources")
    if child_resources is not None:
        import capo_redshift.types.snapshot_identifier_list

        out["resources"] = (
            capo_redshift.types.snapshot_identifier_list._deserialize_query(
                child_resources
            )
        )
    child_errors = el.find("Errors")
    if child_errors is not None:
        import capo_redshift.types.batch_snapshot_operation_error_list

        out["errors"] = (
            capo_redshift.types.batch_snapshot_operation_error_list._deserialize_query(
                child_errors
            )
        )
    return out
