"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadShare``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.permission_type
    import capo_wellarchitected.types.share_id
    import capo_wellarchitected.types.share_status
    import capo_wellarchitected.types.shared_with
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_name


class WorkloadShare(TypedDict, closed=True):
    share_id: NotRequired["capo_wellarchitected.types.share_id.ShareId"]
    shared_by: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    shared_with: NotRequired["capo_wellarchitected.types.shared_with.SharedWith"]
    permission_type: NotRequired[
        "capo_wellarchitected.types.permission_type.PermissionType"
    ]
    status: NotRequired["capo_wellarchitected.types.share_status.ShareStatus"]
    workload_name: NotRequired["capo_wellarchitected.types.workload_name.WorkloadName"]
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkloadShare:
    out: WorkloadShare = {}  # type: ignore[typeddict-item]
    if data.get("ShareId") is not None:
        out["share_id"] = data["ShareId"]
    if data.get("SharedBy") is not None:
        out["shared_by"] = data["SharedBy"]
    if data.get("SharedWith") is not None:
        out["shared_with"] = data["SharedWith"]
    if data.get("PermissionType") is not None:
        import capo_wellarchitected.types.permission_type

        out["permission_type"] = (
            capo_wellarchitected.types.permission_type._deserialize_json(
                data["PermissionType"]
            )
        )
    if data.get("Status") is not None:
        import capo_wellarchitected.types.share_status

        out["status"] = capo_wellarchitected.types.share_status._deserialize_json(
            data["Status"]
        )
    if data.get("WorkloadName") is not None:
        out["workload_name"] = data["WorkloadName"]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    return out
