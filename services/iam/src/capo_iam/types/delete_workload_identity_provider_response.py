"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.deletion_task_id_type


class DeleteWorkloadIdentityProviderResponse(TypedDict, closed=True):
    deletion_task_id: NotRequired[
        "capo_iam.types.deletion_task_id_type.DeletionTaskIdType"
    ]
    """<p>The identifier of the deletion. Pass it to <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProviderDeletionStatus.html">GetWorkloadIdentityProviderDeletionStatus</a> to read the deletion's status.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteWorkloadIdentityProviderResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "deletion_task_id" in value:
        pairs.append((f"{key_prefix}DeletionTaskId", str(value["deletion_task_id"])))


def deserialize_query(el: Element) -> DeleteWorkloadIdentityProviderResponse:
    out: DeleteWorkloadIdentityProviderResponse = {}  # type: ignore[typeddict-item]
    child_deletion_task_id = el.find("DeletionTaskId")
    if child_deletion_task_id is not None:
        out["deletion_task_id"] = str(child_deletion_task_id.text or "")
    return out
