"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#CreateRoleAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.amazon_resource_name
    import capo_redshift_serverless.types.principal_output
    import capo_redshift_serverless.types.role_type_name


class CreateRoleAssociationResponse(TypedDict, closed=True):
    target_arn: NotRequired[
        "capo_redshift_serverless.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the default endpoint.</p>"""
    role_type: NotRequired["capo_redshift_serverless.types.role_type_name.RoleTypeName"]
    """<p>The system-defined role the principal is associated with.</p>"""
    principal: NotRequired[
        "capo_redshift_serverless.types.principal_output.PrincipalOutput"
    ]
    """<p>The associated principal, including its resolved unique ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRoleAssociationResponse:
    out: CreateRoleAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("targetArn") is not None:
        out["target_arn"] = data["targetArn"]
    if data.get("roleType") is not None:
        out["role_type"] = data["roleType"]
    if data.get("principal") is not None:
        import capo_redshift_serverless.types.principal_output

        out["principal"] = (
            capo_redshift_serverless.types.principal_output._deserialize_aws_json_1_1(
                data["principal"]
            )
        )
    return out
