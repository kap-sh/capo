"""Generated from Smithy shape ``com.amazonaws.iam#GetServiceLinkedRoleDeletionStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.deletion_task_id_type


class GetServiceLinkedRoleDeletionStatusRequest(TypedDict, closed=True):
    deletion_task_id: "capo_iam.types.deletion_task_id_type.DeletionTaskIdType"
    """<p>The deletion task identifier. This identifier is returned by the <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteServiceLinkedRole.html">DeleteServiceLinkedRole</a> operation in the format <code>task/aws-service-role/&lt;service-principal-name&gt;/&lt;role-name&gt;/&lt;task-uuid&gt;</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetServiceLinkedRoleDeletionStatusRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DeletionTaskId", str(value["deletion_task_id"])))
