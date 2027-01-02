"""Generated from Smithy shape ``com.amazonaws.connect#DisassociateWorkspaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.failed_batch_association_summary_list
    import capo_connect.types.successful_batch_association_summary_list


class DisassociateWorkspaceResponse(TypedDict, closed=True):
    successful_list: NotRequired[
        "capo_connect.types.successful_batch_association_summary_list.SuccessfulBatchAssociationSummaryList"
    ]
    """<p>A list of resources that were successfully disassociated from the workspace.</p>"""
    failed_list: NotRequired[
        "capo_connect.types.failed_batch_association_summary_list.FailedBatchAssociationSummaryList"
    ]
    """<p>A list of resources that failed to be disassociated from the workspace, including error details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateWorkspaceResponse:
    out: DisassociateWorkspaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("SuccessfulList") is not None:
        import capo_connect.types.successful_batch_association_summary_list

        out["successful_list"] = (
            capo_connect.types.successful_batch_association_summary_list._deserialize_json(
                data["SuccessfulList"]
            )
        )
    if data.get("FailedList") is not None:
        import capo_connect.types.failed_batch_association_summary_list

        out["failed_list"] = (
            capo_connect.types.failed_batch_association_summary_list._deserialize_json(
                data["FailedList"]
            )
        )
    return out
