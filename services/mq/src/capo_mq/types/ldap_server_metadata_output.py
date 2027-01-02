"""Generated from Smithy shape ``com.amazonaws.mq#LdapServerMetadataOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean
    import capo_mq.types.__list_of__string
    import capo_mq.types.__string


class LdapServerMetadataOutput(TypedDict, closed=True):
    hosts: NotRequired["capo_mq.types.__list_of__string.__listOf__string"]
    """<p>Specifies the location of the LDAP server such as Directory Service for Microsoft Active Directory. Optional failover server.</p>"""
    role_base: NotRequired["capo_mq.types.__string.__string"]
    """<p>The distinguished name of the node in the directory information tree (DIT) to search for roles or groups. For example, ou=group, ou=corp, dc=corp, dc=example, dc=com.</p>"""
    role_name: NotRequired["capo_mq.types.__string.__string"]
    """<p>Specifies the LDAP attribute that identifies the group name attribute in the object returned from the group membership query.</p>"""
    role_search_matching: NotRequired["capo_mq.types.__string.__string"]
    """<p>The LDAP search filter used to find roles within the roleBase. The distinguished name of the user matched by userSearchMatching is substituted into the {0} placeholder in the search filter. The client's username is substituted into the {1} placeholder. For example, if you set this option to (member=uid={1})for the user janedoe, the search filter becomes (member=uid=janedoe) after string substitution. It matches all role entries that have a member attribute equal to uid=janedoe under the subtree selected by the roleBase.</p>"""
    role_search_subtree: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>The directory search scope for the role. If set to true, scope is to search the entire subtree.</p>"""
    service_account_username: NotRequired["capo_mq.types.__string.__string"]
    """<p>Service account username. A service account is an account in your LDAP server that has access to initiate a connection. For example, cn=admin,dc=corp, dc=example, dc=com.</p>"""
    user_base: NotRequired["capo_mq.types.__string.__string"]
    """<p>Select a particular subtree of the directory information tree (DIT) to search for user entries. The subtree is specified by a DN, which specifies the base node of the subtree. For example, by setting this option to ou=Users,ou=corp, dc=corp, dc=example, dc=com, the search for user entries is restricted to the subtree beneath ou=Users, ou=corp, dc=corp, dc=example, dc=com.</p>"""
    user_role_name: NotRequired["capo_mq.types.__string.__string"]
    """<p>Specifies the name of the LDAP attribute for the user group membership.</p>"""
    user_search_matching: NotRequired["capo_mq.types.__string.__string"]
    """<p>The LDAP search filter used to find users within the userBase. The client's username is substituted into the {0} placeholder in the search filter. For example, if this option is set to (uid={0}) and the received username is janedoe, the search filter becomes (uid=janedoe) after string substitution. It will result in matching an entry like uid=janedoe, ou=Users,ou=corp, dc=corp, dc=example, dc=com.</p>"""
    user_search_subtree: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>The directory search scope for the user. If set to true, scope is to search the entire subtree.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LdapServerMetadataOutput:
    out: LdapServerMetadataOutput = {}  # type: ignore[typeddict-item]
    if data.get("hosts") is not None:
        import capo_mq.types.__list_of__string

        out["hosts"] = capo_mq.types.__list_of__string._deserialize_json(data["hosts"])
    if data.get("roleBase") is not None:
        out["role_base"] = data["roleBase"]
    if data.get("roleName") is not None:
        out["role_name"] = data["roleName"]
    if data.get("roleSearchMatching") is not None:
        out["role_search_matching"] = data["roleSearchMatching"]
    if data.get("roleSearchSubtree") is not None:
        out["role_search_subtree"] = data["roleSearchSubtree"]
    if data.get("serviceAccountUsername") is not None:
        out["service_account_username"] = data["serviceAccountUsername"]
    if data.get("userBase") is not None:
        out["user_base"] = data["userBase"]
    if data.get("userRoleName") is not None:
        out["user_role_name"] = data["userRoleName"]
    if data.get("userSearchMatching") is not None:
        out["user_search_matching"] = data["userSearchMatching"]
    if data.get("userSearchSubtree") is not None:
        out["user_search_subtree"] = data["userSearchSubtree"]
    return out
