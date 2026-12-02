"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_template_deletion_status_type


class DeleteWorkloadIdentityTemplateResponse(TypedDict, closed=True):
    workload_identity_template_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the deleted template.</p>"""
    status: "capo_iam.types.workload_identity_template_deletion_status_type.WorkloadIdentityTemplateDeletionStatusType"
    """<p>The status of the deletion.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteWorkloadIdentityTemplateResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityTemplateArn",
            str(value["workload_identity_template_arn"]),
        )
    )
    import capo_iam.types.workload_identity_template_deletion_status_type

    capo_iam.types.workload_identity_template_deletion_status_type.serialize_query(
        value["status"], pairs, f"{key_prefix}Status"
    )


def deserialize_query(el: Element) -> DeleteWorkloadIdentityTemplateResponse:
    out: DeleteWorkloadIdentityTemplateResponse = {}  # type: ignore[typeddict-item]
    child_workload_identity_template_arn = el.find("WorkloadIdentityTemplateArn")
    if child_workload_identity_template_arn is not None:
        out["workload_identity_template_arn"] = str(
            child_workload_identity_template_arn.text or ""
        )
    else:
        out["workload_identity_template_arn"] = ""
    child_status = el.find("Status")
    if child_status is not None:
        import capo_iam.types.workload_identity_template_deletion_status_type

        out["status"] = (
            capo_iam.types.workload_identity_template_deletion_status_type.deserialize_query(
                child_status
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_iam.types.workload_identity_template_deletion_status_type.WorkloadIdentityTemplateDeletionStatusType",
            "",
        )
    return out
