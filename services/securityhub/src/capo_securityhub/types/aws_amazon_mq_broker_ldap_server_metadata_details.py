"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsAmazonMqBrokerLdapServerMetadataDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class AwsAmazonMqBrokerLdapServerMetadataDetails(TypedDict, closed=True):
    hosts: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p> Specifies the location of the LDAP server, such as Amazon Web Services Directory Service for Microsoft Active Directory. </p>"""
    role_base: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The distinguished name of the node in the directory information tree (DIT) to search for roles or groups. </p>"""
    role_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The group name attribute in a role entry whose value is the name of that role. </p>"""
    role_search_matching: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The LDAP search filter used to find roles within the <code>roleBase</code>. </p>"""
    role_search_subtree: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p> The directory search scope for the role. If set to <code>true</code>, the scope is to search the entire subtree. </p>"""
    service_account_username: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> A username for the service account, which is an account in your LDAP server that has access to initiate a connection. </p>"""
    user_base: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> Selects a particular subtree of the directory information tree (DIT) to search for user entries. </p>"""
    user_role_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The name of the LDAP attribute in the user's directory entry for the user's group membership. </p>"""
    user_search_matching: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The LDAP search filter used to find users within the <code>userBase</code>. </p>"""
    user_search_subtree: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p> The directory search scope for the user. If set to true, the scope is to search the entire subtree. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsAmazonMqBrokerLdapServerMetadataDetails) -> dict:
    out: dict = {}
    if "hosts" in value:
        import capo_securityhub.types.string_list

        out["Hosts"] = capo_securityhub.types.string_list._serialize_json(
            value["hosts"]
        )
    if "role_base" in value:
        out["RoleBase"] = value["role_base"]
    if "role_name" in value:
        out["RoleName"] = value["role_name"]
    if "role_search_matching" in value:
        out["RoleSearchMatching"] = value["role_search_matching"]
    if "role_search_subtree" in value:
        out["RoleSearchSubtree"] = value["role_search_subtree"]
    if "service_account_username" in value:
        out["ServiceAccountUsername"] = value["service_account_username"]
    if "user_base" in value:
        out["UserBase"] = value["user_base"]
    if "user_role_name" in value:
        out["UserRoleName"] = value["user_role_name"]
    if "user_search_matching" in value:
        out["UserSearchMatching"] = value["user_search_matching"]
    if "user_search_subtree" in value:
        out["UserSearchSubtree"] = value["user_search_subtree"]
    return out


def _deserialize_json(data: dict) -> AwsAmazonMqBrokerLdapServerMetadataDetails:
    out: AwsAmazonMqBrokerLdapServerMetadataDetails = {}  # type: ignore[typeddict-item]
    if data.get("Hosts") is not None:
        import capo_securityhub.types.string_list

        out["hosts"] = capo_securityhub.types.string_list._deserialize_json(
            data["Hosts"]
        )
    if data.get("RoleBase") is not None:
        out["role_base"] = data["RoleBase"]
    if data.get("RoleName") is not None:
        out["role_name"] = data["RoleName"]
    if data.get("RoleSearchMatching") is not None:
        out["role_search_matching"] = data["RoleSearchMatching"]
    if data.get("RoleSearchSubtree") is not None:
        out["role_search_subtree"] = data["RoleSearchSubtree"]
    if data.get("ServiceAccountUsername") is not None:
        out["service_account_username"] = data["ServiceAccountUsername"]
    if data.get("UserBase") is not None:
        out["user_base"] = data["UserBase"]
    if data.get("UserRoleName") is not None:
        out["user_role_name"] = data["UserRoleName"]
    if data.get("UserSearchMatching") is not None:
        out["user_search_matching"] = data["UserSearchMatching"]
    if data.get("UserSearchSubtree") is not None:
        out["user_search_subtree"] = data["UserSearchSubtree"]
    return out
