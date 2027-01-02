"""Generated from Smithy shape ``com.amazonaws.iam#GetWorkloadIdentityProviderDeletionStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.deletion_task_id_type


class GetWorkloadIdentityProviderDeletionStatusRequest(TypedDict, closed=True):
    deletion_task_id: "capo_iam.types.deletion_task_id_type.DeletionTaskIdType"
    """<p>The identifier of the deletion to read, which is the value returned by <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProvider.html">DeleteWorkloadIdentityProvider</a>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetWorkloadIdentityProviderDeletionStatusRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DeletionTaskId", str(value["deletion_task_id"])))
