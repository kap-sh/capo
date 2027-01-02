"""Generated from Smithy shape ``com.amazonaws.sagemaker#PartnerAppConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.assigned_group_patterns_list
    import capo_sagemaker.types.partner_app_admin_user_list
    import capo_sagemaker.types.partner_app_arguments
    import capo_sagemaker.types.partner_app_event_bridge_configuration
    import capo_sagemaker.types.role_group_assignments_list


class PartnerAppConfig(TypedDict, closed=True):
    admin_users: NotRequired[
        "capo_sagemaker.types.partner_app_admin_user_list.PartnerAppAdminUserList"
    ]
    """<p>The list of users that are given admin access to the SageMaker Partner AI App.</p>"""
    arguments: NotRequired[
        "capo_sagemaker.types.partner_app_arguments.PartnerAppArguments"
    ]
    """<p>This is a map of required inputs for a SageMaker Partner AI App. Based on the application type, the map is populated with a key and value pair that is specific to the user and application.</p>"""
    assigned_group_patterns: NotRequired[
        "capo_sagemaker.types.assigned_group_patterns_list.AssignedGroupPatternsList"
    ]
    """<p>A list of Amazon Web Services IAM Identity Center group patterns that can access the SageMaker Partner AI App. Group names support wildcard matching using <code>*</code>. An empty list indicates the app will not use Identity Center group features. All groups specified in <code>RoleGroupAssignments</code> must match patterns in this list.</p>"""
    role_group_assignments: NotRequired[
        "capo_sagemaker.types.role_group_assignments_list.RoleGroupAssignmentsList"
    ]
    """<p>A map of in-app roles to Amazon Web Services IAM Identity Center group patterns. Groups assigned to specific roles receive those permissions, while groups in <code>AssignedGroupPatterns</code> but not in this map receive default in-app role depending on app type. Group patterns support wildcard matching using <code>*</code>. Currently supported by Fiddler version 1.3 and later with roles: <code>ORG_MEMBER</code> (default) and <code>ORG_ADMIN</code>.</p>"""
    event_bridge_configuration: NotRequired[
        "capo_sagemaker.types.partner_app_event_bridge_configuration.PartnerAppEventBridgeConfiguration"
    ]
    """<p>The Amazon EventBridge event bus that the SageMaker Partner AI App publishes alert events to. Supported only for Comet apps. If you don't specify this parameter, the app publishes to the default event bus in your account.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartnerAppConfig) -> dict:
    out: dict = {}
    if "admin_users" in value:
        import capo_sagemaker.types.partner_app_admin_user_list

        out["AdminUsers"] = (
            capo_sagemaker.types.partner_app_admin_user_list._serialize_aws_json_1_1(
                value["admin_users"]
            )
        )
    if "arguments" in value:
        import capo_sagemaker.types.partner_app_arguments

        out["Arguments"] = (
            capo_sagemaker.types.partner_app_arguments._serialize_aws_json_1_1(
                value["arguments"]
            )
        )
    if "assigned_group_patterns" in value:
        import capo_sagemaker.types.assigned_group_patterns_list

        out["AssignedGroupPatterns"] = (
            capo_sagemaker.types.assigned_group_patterns_list._serialize_aws_json_1_1(
                value["assigned_group_patterns"]
            )
        )
    if "role_group_assignments" in value:
        import capo_sagemaker.types.role_group_assignments_list

        out["RoleGroupAssignments"] = (
            capo_sagemaker.types.role_group_assignments_list._serialize_aws_json_1_1(
                value["role_group_assignments"]
            )
        )
    if "event_bridge_configuration" in value:
        import capo_sagemaker.types.partner_app_event_bridge_configuration

        out["EventBridgeConfiguration"] = (
            capo_sagemaker.types.partner_app_event_bridge_configuration._serialize_aws_json_1_1(
                value["event_bridge_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> PartnerAppConfig:
    out: PartnerAppConfig = {}  # type: ignore[typeddict-item]
    if data.get("AdminUsers") is not None:
        import capo_sagemaker.types.partner_app_admin_user_list

        out["admin_users"] = (
            capo_sagemaker.types.partner_app_admin_user_list._deserialize_aws_json_1_1(
                data["AdminUsers"]
            )
        )
    if data.get("Arguments") is not None:
        import capo_sagemaker.types.partner_app_arguments

        out["arguments"] = (
            capo_sagemaker.types.partner_app_arguments._deserialize_aws_json_1_1(
                data["Arguments"]
            )
        )
    if data.get("AssignedGroupPatterns") is not None:
        import capo_sagemaker.types.assigned_group_patterns_list

        out["assigned_group_patterns"] = (
            capo_sagemaker.types.assigned_group_patterns_list._deserialize_aws_json_1_1(
                data["AssignedGroupPatterns"]
            )
        )
    if data.get("RoleGroupAssignments") is not None:
        import capo_sagemaker.types.role_group_assignments_list

        out["role_group_assignments"] = (
            capo_sagemaker.types.role_group_assignments_list._deserialize_aws_json_1_1(
                data["RoleGroupAssignments"]
            )
        )
    if data.get("EventBridgeConfiguration") is not None:
        import capo_sagemaker.types.partner_app_event_bridge_configuration

        out["event_bridge_configuration"] = (
            capo_sagemaker.types.partner_app_event_bridge_configuration._deserialize_aws_json_1_1(
                data["EventBridgeConfiguration"]
            )
        )
    return out
