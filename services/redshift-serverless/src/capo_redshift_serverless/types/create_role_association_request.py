"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#CreateRoleAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.amazon_resource_name
    import capo_redshift_serverless.types.principal_input
    import capo_redshift_serverless.types.role_type_name


class CreateRoleAssociationRequest(TypedDict, closed=True):
    target_arn: "capo_redshift_serverless.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the default endpoint. Only <code>express-default</code> is supported, and it must be in the same Amazon Web Services account as the caller. The ARN format is <code>arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default</code>, for example <code>arn:aws:redshift-serverless:us-east-1:111122223333:workgroup/express/express-default</code>.</p>"""
    role_type: "capo_redshift_serverless.types.role_type_name.RoleTypeName"
    """<p>The case-sensitive system-defined role to associate the principal with. Valid values are <code>sys:superuser</code>, <code>sys:operator</code>, <code>sys:dba</code>, <code>sys:secadmin</code>, and <code>sys:monitor</code>. On the express configuration, <code>sys:operator</code>, <code>sys:dba</code>, and <code>sys:superuser</code> give the same permissions.</p>"""
    principal: "capo_redshift_serverless.types.principal_input.PrincipalInput"
    """<p>The IAM role or IAM user to associate with the role type, specified by its ARN. The principal must exist and must be in the same Amazon Web Services account as the caller.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateRoleAssociationRequest) -> dict:
    out: dict = {}
    out["targetArn"] = value["target_arn"]
    out["roleType"] = value["role_type"]
    import capo_redshift_serverless.types.principal_input

    out["principal"] = (
        capo_redshift_serverless.types.principal_input.serialize_aws_json_1_1(
            value["principal"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateRoleAssociationRequest:
    out: CreateRoleAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("targetArn") is not None:
        out["target_arn"] = data["targetArn"]
    else:
        out["target_arn"] = ""
    if data.get("roleType") is not None:
        out["role_type"] = data["roleType"]
    else:
        out["role_type"] = ""
    if data.get("principal") is not None:
        import capo_redshift_serverless.types.principal_input

        out["principal"] = (
            capo_redshift_serverless.types.principal_input.deserialize_aws_json_1_1(
                data["principal"]
            )
        )
    else:
        out["principal"] = {"$unknown": {"name": ""}}
    return out
