"""Generated from Smithy shape ``com.amazonaws.redshift#SystemRolesFederationSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.system_role_name_list


class SystemRolesFederationSetting(TypedDict, closed=True):
    roles: NotRequired["capo_redshift.types.system_role_name_list.SystemRoleNameList"]
    """<p>The Amazon Redshift system-defined roles that an IdP group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see <a href="https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html">System-defined roles</a> in the Amazon Redshift Database Developer Guide.</p>"""
    inherited: NotRequired["capo_redshift.types.boolean_optional.BooleanOptional"]
    """<p>Whether the system roles federation setting is inherited from the account. If <code>false</code>, the account-level setting is overridden for this cluster.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SystemRolesFederationSetting, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "roles" in value:
        import capo_redshift.types.system_role_name_list

        capo_redshift.types.system_role_name_list._serialize_query(
            value["roles"], pairs, f"{key_prefix}Roles"
        )
    if "inherited" in value:
        pairs.append(
            (f"{key_prefix}Inherited", "true" if value["inherited"] else "false")
        )


def _deserialize_query(el: Element) -> SystemRolesFederationSetting:
    out: SystemRolesFederationSetting = {}  # type: ignore[typeddict-item]
    child_roles = el.find("Roles")
    if child_roles is not None:
        import capo_redshift.types.system_role_name_list

        out["roles"] = capo_redshift.types.system_role_name_list._deserialize_query(
            child_roles
        )
    child_inherited = el.find("Inherited")
    if child_inherited is not None:
        out["inherited"] = (child_inherited.text or "").lower() == "true"
    return out
