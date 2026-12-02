"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteRoleAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.amazon_resource_name
    import capo_redshift_serverless.types.principal_output
    import capo_redshift_serverless.types.role_type_name


class DeleteRoleAssociationResponse(TypedDict, closed=True):
    target_arn: NotRequired[
        "capo_redshift_serverless.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the default endpoint.</p>"""
    role_type: NotRequired["capo_redshift_serverless.types.role_type_name.RoleTypeName"]
    """<p>The system-defined role specified in the request.</p>"""
    principal: NotRequired[
        "capo_redshift_serverless.types.principal_output.PrincipalOutput"
    ]
    """<p>The principal from the request. If the request removed an existing association, the response includes its resolved unique ID. If no association existed, the response omits the resolved unique ID.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteRoleAssociationResponse) -> dict:
    out: dict = {}
    if "target_arn" in value:
        out["targetArn"] = value["target_arn"]
    if "role_type" in value:
        out["roleType"] = value["role_type"]
    if "principal" in value:
        import capo_redshift_serverless.types.principal_output

        out["principal"] = (
            capo_redshift_serverless.types.principal_output.serialize_aws_json_1_1(
                value["principal"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteRoleAssociationResponse:
    out: DeleteRoleAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("targetArn") is not None:
        out["target_arn"] = data["targetArn"]
    if data.get("roleType") is not None:
        out["role_type"] = data["roleType"]
    if data.get("principal") is not None:
        import capo_redshift_serverless.types.principal_output

        out["principal"] = (
            capo_redshift_serverless.types.principal_output.deserialize_aws_json_1_1(
                data["principal"]
            )
        )
    return out
