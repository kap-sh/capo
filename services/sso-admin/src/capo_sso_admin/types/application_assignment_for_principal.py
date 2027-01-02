"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ApplicationAssignmentForPrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.application_arn
    import capo_sso_admin.types.principal_id
    import capo_sso_admin.types.principal_type


class ApplicationAssignmentForPrincipal(TypedDict, closed=True):
    application_arn: NotRequired["capo_sso_admin.types.application_arn.ApplicationArn"]
    """<p>The ARN of the application to which the specified principal is assigned.</p>"""
    principal_id: NotRequired["capo_sso_admin.types.principal_id.PrincipalId"]
    """<p>The unique identifier of the principal assigned to the application.</p>"""
    principal_type: NotRequired["capo_sso_admin.types.principal_type.PrincipalType"]
    """<p>The type of the principal assigned to the application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApplicationAssignmentForPrincipal:
    out: ApplicationAssignmentForPrincipal = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationArn") is not None:
        out["application_arn"] = data["ApplicationArn"]
    if data.get("PrincipalId") is not None:
        out["principal_id"] = data["PrincipalId"]
    if data.get("PrincipalType") is not None:
        import capo_sso_admin.types.principal_type

        out["principal_type"] = (
            capo_sso_admin.types.principal_type._deserialize_aws_json_1_1(
                data["PrincipalType"]
            )
        )
    return out
