"""Generated from Smithy shape ``com.amazonaws.ssm#PatchStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.date_time
    import capo_ssm.types.patch_compliance_level
    import capo_ssm.types.patch_deployment_status


class PatchStatus(TypedDict, closed=True):
    deployment_status: NotRequired[
        "capo_ssm.types.patch_deployment_status.PatchDeploymentStatus"
    ]
    """<p>The approval status of a patch.</p>"""
    compliance_level: NotRequired[
        "capo_ssm.types.patch_compliance_level.PatchComplianceLevel"
    ]
    """<p>The compliance severity level for a patch.</p>"""
    approval_date: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The date the patch was approved (or will be approved if the status is <code>PENDING_APPROVAL</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PatchStatus:
    out: PatchStatus = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentStatus") is not None:
        import capo_ssm.types.patch_deployment_status

        out["deployment_status"] = (
            capo_ssm.types.patch_deployment_status._deserialize_aws_json_1_1(
                data["DeploymentStatus"]
            )
        )
    if data.get("ComplianceLevel") is not None:
        import capo_ssm.types.patch_compliance_level

        out["compliance_level"] = (
            capo_ssm.types.patch_compliance_level._deserialize_aws_json_1_1(
                data["ComplianceLevel"]
            )
        )
    if data.get("ApprovalDate") is not None:
        import capo_ssm.types.date_time

        out["approval_date"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["ApprovalDate"]
        )
    return out
