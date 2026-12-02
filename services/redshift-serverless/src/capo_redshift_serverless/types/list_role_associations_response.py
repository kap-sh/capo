"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListRoleAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.amazon_resource_name
    import capo_redshift_serverless.types.role_association_list


class ListRoleAssociationsResponse(TypedDict, closed=True):
    target_arn: NotRequired[
        "capo_redshift_serverless.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the default endpoint.</p>"""
    role_associations: (
        "capo_redshift_serverless.types.role_association_list.RoleAssociationList"
    )
    """<p>The existing role associations, grouped by role type. The list is empty when no associations match the request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListRoleAssociationsResponse) -> dict:
    out: dict = {}
    if "target_arn" in value:
        out["targetArn"] = value["target_arn"]
    import capo_redshift_serverless.types.role_association_list

    out["roleAssociations"] = (
        capo_redshift_serverless.types.role_association_list.serialize_aws_json_1_1(
            value["role_associations"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListRoleAssociationsResponse:
    out: ListRoleAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("targetArn") is not None:
        out["target_arn"] = data["targetArn"]
    if data.get("roleAssociations") is not None:
        import capo_redshift_serverless.types.role_association_list

        out["role_associations"] = (
            capo_redshift_serverless.types.role_association_list.deserialize_aws_json_1_1(
                data["roleAssociations"]
            )
        )
    else:
        out["role_associations"] = []
    return out
