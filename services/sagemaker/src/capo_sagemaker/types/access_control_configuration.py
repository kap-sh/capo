"""Generated from Smithy shape ``com.amazonaws.sagemaker#AccessControlConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.access_control_status
    import capo_sagemaker.types.role_arn


class AccessControlConfiguration(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker.types.access_control_status.AccessControlStatus"
    ]
    """<p>Specifies whether the MLflow App uses fine-grained access control (FGAC). If you don't specify this parameter, the app doesn't use FGAC. Valid values:</p> <ul> <li> <p> <code>ENABLED</code> – You must register each principal other than the Platform Admin and grant it access before it has permissions in the app.</p> </li> <li> <p> <code>DISABLED</code> – The app uses IAM-only access.</p> </li> </ul>"""
    admin_principal_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role that you designate as the Platform Admin for the MLflow App. When you use this role while FGAC is enabled, you have unrestricted access inside the app. You can set the Platform Admin only with <code>CreateMlflowApp</code> or <code>UpdateMlflowApp</code>, not from the MLflow UI or MLflow APIs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccessControlConfiguration) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sagemaker.types.access_control_status

        out["Status"] = (
            capo_sagemaker.types.access_control_status._serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "admin_principal_arn" in value:
        out["AdminPrincipalArn"] = value["admin_principal_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AccessControlConfiguration:
    out: AccessControlConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.access_control_status

        out["status"] = (
            capo_sagemaker.types.access_control_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("AdminPrincipalArn") is not None:
        out["admin_principal_arn"] = data["AdminPrincipalArn"]
    return out
