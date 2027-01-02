"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteQueuedReservedInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.failed_queued_purchase_deletion_set
    import capo_ec2.types.successful_queued_purchase_deletion_set


class DeleteQueuedReservedInstancesResult(TypedDict, closed=True):
    successful_queued_purchase_deletions: NotRequired[
        "capo_ec2.types.successful_queued_purchase_deletion_set.SuccessfulQueuedPurchaseDeletionSet"
    ]
    """<p>Information about the queued purchases that were successfully deleted.</p>"""
    failed_queued_purchase_deletions: NotRequired[
        "capo_ec2.types.failed_queued_purchase_deletion_set.FailedQueuedPurchaseDeletionSet"
    ]
    """<p>Information about the queued purchases that could not be deleted.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteQueuedReservedInstancesResult:
    out: DeleteQueuedReservedInstancesResult = {}  # type: ignore[typeddict-item]
    child_successful_queued_purchase_deletions = el.find(
        "successfulQueuedPurchaseDeletionSet"
    )
    if child_successful_queued_purchase_deletions is not None:
        import capo_ec2.types.successful_queued_purchase_deletion_set

        out["successful_queued_purchase_deletions"] = (
            capo_ec2.types.successful_queued_purchase_deletion_set._deserialize_ec2_query(
                child_successful_queued_purchase_deletions
            )
        )
    child_failed_queued_purchase_deletions = el.find("failedQueuedPurchaseDeletionSet")
    if child_failed_queued_purchase_deletions is not None:
        import capo_ec2.types.failed_queued_purchase_deletion_set

        out["failed_queued_purchase_deletions"] = (
            capo_ec2.types.failed_queued_purchase_deletion_set._deserialize_ec2_query(
                child_failed_queued_purchase_deletions
            )
        )
    return out
