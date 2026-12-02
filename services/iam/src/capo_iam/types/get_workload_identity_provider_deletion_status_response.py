"""Generated from Smithy shape ``com.amazonaws.iam#GetWorkloadIdentityProviderDeletionStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.deletion_task_status_type


class GetWorkloadIdentityProviderDeletionStatusResponse(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the provider the deletion applied to.</p>"""
    status: "capo_iam.types.deletion_task_status_type.DeletionTaskStatusType"
    """<p>The state of the deletion. <code>SUCCEEDED</code> means the deletion completed.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetWorkloadIdentityProviderDeletionStatusResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityProviderArn",
            str(value["workload_identity_provider_arn"]),
        )
    )
    import capo_iam.types.deletion_task_status_type

    capo_iam.types.deletion_task_status_type.serialize_query(
        value["status"], pairs, f"{key_prefix}Status"
    )


def deserialize_query(el: Element) -> GetWorkloadIdentityProviderDeletionStatusResponse:
    out: GetWorkloadIdentityProviderDeletionStatusResponse = {}  # type: ignore[typeddict-item]
    child_workload_identity_provider_arn = el.find("WorkloadIdentityProviderArn")
    if child_workload_identity_provider_arn is not None:
        out["workload_identity_provider_arn"] = str(
            child_workload_identity_provider_arn.text or ""
        )
    else:
        out["workload_identity_provider_arn"] = ""
    child_status = el.find("Status")
    if child_status is not None:
        import capo_iam.types.deletion_task_status_type

        out["status"] = capo_iam.types.deletion_task_status_type.deserialize_query(
            child_status
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_iam.types.deletion_task_status_type.DeletionTaskStatusType", ""
        )
    return out
