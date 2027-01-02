"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#RoleAssociationEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.principal_output_list
    import capo_redshift_serverless.types.role_type_name


class RoleAssociationEntry(TypedDict, closed=True):
    role_type: "capo_redshift_serverless.types.role_type_name.RoleTypeName"
    """<p>The system-defined role.</p>"""
    principals: (
        "capo_redshift_serverless.types.principal_output_list.PrincipalOutputList"
    )
    """<p>The principals associated with the role type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RoleAssociationEntry:
    out: RoleAssociationEntry = {}  # type: ignore[typeddict-item]
    if data.get("roleType") is not None:
        out["role_type"] = data["roleType"]
    else:
        out["role_type"] = ""
    if data.get("principals") is not None:
        import capo_redshift_serverless.types.principal_output_list

        out["principals"] = (
            capo_redshift_serverless.types.principal_output_list._deserialize_aws_json_1_1(
                data["principals"]
            )
        )
    else:
        out["principals"] = []
    return out
