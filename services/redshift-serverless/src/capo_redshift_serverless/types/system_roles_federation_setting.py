"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#SystemRolesFederationSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.system_role_name_list


class SystemRolesFederationSetting(TypedDict, closed=True):
    roles: NotRequired[
        "capo_redshift_serverless.types.system_role_name_list.SystemRoleNameList"
    ]
    """<p>The Amazon Redshift system-defined roles that an IdP group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see <a href="https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html">System-defined roles</a> in the Amazon Redshift Database Developer Guide.</p>"""
    inherited: NotRequired["bool"]
    """<p>Whether the system roles federation setting is inherited from the account. If <code>false</code>, the account-level setting is overridden for this namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemRolesFederationSetting) -> dict:
    out: dict = {}
    if "roles" in value:
        import capo_redshift_serverless.types.system_role_name_list

        out["roles"] = (
            capo_redshift_serverless.types.system_role_name_list._serialize_aws_json_1_1(
                value["roles"]
            )
        )
    if "inherited" in value:
        out["inherited"] = value["inherited"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SystemRolesFederationSetting:
    out: SystemRolesFederationSetting = {}  # type: ignore[typeddict-item]
    if data.get("roles") is not None:
        import capo_redshift_serverless.types.system_role_name_list

        out["roles"] = (
            capo_redshift_serverless.types.system_role_name_list._deserialize_aws_json_1_1(
                data["roles"]
            )
        )
    if data.get("inherited") is not None:
        out["inherited"] = data["inherited"]
    return out
