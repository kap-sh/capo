"""Generated from Smithy shape ``com.amazonaws.workmail#AccessControlRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.access_control_rule_description
    import capo_workmail.types.access_control_rule_effect
    import capo_workmail.types.access_control_rule_name
    import capo_workmail.types.actions_list
    import capo_workmail.types.impersonation_role_id_list
    import capo_workmail.types.ip_range_list
    import capo_workmail.types.timestamp
    import capo_workmail.types.user_id_list


class AccessControlRule(TypedDict, closed=True):
    name: NotRequired[
        "capo_workmail.types.access_control_rule_name.AccessControlRuleName"
    ]
    """<p>The rule name.</p>"""
    effect: NotRequired[
        "capo_workmail.types.access_control_rule_effect.AccessControlRuleEffect"
    ]
    """<p>The rule effect.</p>"""
    description: NotRequired[
        "capo_workmail.types.access_control_rule_description.AccessControlRuleDescription"
    ]
    """<p>The rule description.</p>"""
    ip_ranges: NotRequired["capo_workmail.types.ip_range_list.IpRangeList"]
    """<p>IPv4 CIDR ranges to include in the rule.</p>"""
    not_ip_ranges: NotRequired["capo_workmail.types.ip_range_list.IpRangeList"]
    """<p>IPv4 CIDR ranges to exclude from the rule.</p>"""
    actions: NotRequired["capo_workmail.types.actions_list.ActionsList"]
    """<p>Access protocol actions to include in the rule. Valid values include <code>ActiveSync</code>, <code>AutoDiscover</code>, <code>EWS</code>, <code>IMAP</code>, <code>SMTP</code>, <code>WindowsOutlook</code>, and <code>WebMail</code>.</p>"""
    not_actions: NotRequired["capo_workmail.types.actions_list.ActionsList"]
    """<p>Access protocol actions to exclude from the rule. Valid values include <code>ActiveSync</code>, <code>AutoDiscover</code>, <code>EWS</code>, <code>IMAP</code>, <code>SMTP</code>, <code>WindowsOutlook</code>, and <code>WebMail</code>.</p>"""
    user_ids: NotRequired["capo_workmail.types.user_id_list.UserIdList"]
    """<p>User IDs to include in the rule.</p>"""
    not_user_ids: NotRequired["capo_workmail.types.user_id_list.UserIdList"]
    """<p>User IDs to exclude from the rule.</p>"""
    date_created: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date that the rule was created.</p>"""
    date_modified: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date that the rule was modified.</p>"""
    impersonation_role_ids: NotRequired[
        "capo_workmail.types.impersonation_role_id_list.ImpersonationRoleIdList"
    ]
    """<p>Impersonation role IDs to include in the rule.</p>"""
    not_impersonation_role_ids: NotRequired[
        "capo_workmail.types.impersonation_role_id_list.ImpersonationRoleIdList"
    ]
    """<p>Impersonation role IDs to exclude from the rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AccessControlRule:
    out: AccessControlRule = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Effect") is not None:
        import capo_workmail.types.access_control_rule_effect

        out["effect"] = (
            capo_workmail.types.access_control_rule_effect._deserialize_aws_json_1_1(
                data["Effect"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("IpRanges") is not None:
        import capo_workmail.types.ip_range_list

        out["ip_ranges"] = capo_workmail.types.ip_range_list._deserialize_aws_json_1_1(
            data["IpRanges"]
        )
    if data.get("NotIpRanges") is not None:
        import capo_workmail.types.ip_range_list

        out["not_ip_ranges"] = (
            capo_workmail.types.ip_range_list._deserialize_aws_json_1_1(
                data["NotIpRanges"]
            )
        )
    if data.get("Actions") is not None:
        import capo_workmail.types.actions_list

        out["actions"] = capo_workmail.types.actions_list._deserialize_aws_json_1_1(
            data["Actions"]
        )
    if data.get("NotActions") is not None:
        import capo_workmail.types.actions_list

        out["not_actions"] = capo_workmail.types.actions_list._deserialize_aws_json_1_1(
            data["NotActions"]
        )
    if data.get("UserIds") is not None:
        import capo_workmail.types.user_id_list

        out["user_ids"] = capo_workmail.types.user_id_list._deserialize_aws_json_1_1(
            data["UserIds"]
        )
    if data.get("NotUserIds") is not None:
        import capo_workmail.types.user_id_list

        out["not_user_ids"] = (
            capo_workmail.types.user_id_list._deserialize_aws_json_1_1(
                data["NotUserIds"]
            )
        )
    if data.get("DateCreated") is not None:
        import capo_workmail.types.timestamp

        out["date_created"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateCreated"]
        )
    if data.get("DateModified") is not None:
        import capo_workmail.types.timestamp

        out["date_modified"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateModified"]
        )
    if data.get("ImpersonationRoleIds") is not None:
        import capo_workmail.types.impersonation_role_id_list

        out["impersonation_role_ids"] = (
            capo_workmail.types.impersonation_role_id_list._deserialize_aws_json_1_1(
                data["ImpersonationRoleIds"]
            )
        )
    if data.get("NotImpersonationRoleIds") is not None:
        import capo_workmail.types.impersonation_role_id_list

        out["not_impersonation_role_ids"] = (
            capo_workmail.types.impersonation_role_id_list._deserialize_aws_json_1_1(
                data["NotImpersonationRoleIds"]
            )
        )
    return out
