"""Generated from Smithy shape ``com.amazonaws.redshift#AccountSystemRolesFederation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.system_role_name_list


class AccountSystemRolesFederation(TypedDict, closed=True):
    roles: NotRequired["capo_redshift.types.system_role_name_list.SystemRoleNameList"]
    """<p>The Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see <a href="https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html">System-defined roles</a> in the Amazon Redshift Database Developer Guide.</p> <p>Default: no system-defined roles</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AccountSystemRolesFederation, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "roles" in value:
        import capo_redshift.types.system_role_name_list

        capo_redshift.types.system_role_name_list._serialize_query(
            value["roles"], pairs, f"{key_prefix}Roles"
        )


def _deserialize_query(el: Element) -> AccountSystemRolesFederation:
    out: AccountSystemRolesFederation = {}  # type: ignore[typeddict-item]
    child_roles = el.find("Roles")
    if child_roles is not None:
        import capo_redshift.types.system_role_name_list

        out["roles"] = capo_redshift.types.system_role_name_list._deserialize_query(
            child_roles
        )
    return out
