"""Generated from Smithy shape ``com.amazonaws.workmail#MobileDeviceAccessRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.device_model_list
    import capo_workmail.types.device_operating_system_list
    import capo_workmail.types.device_type_list
    import capo_workmail.types.device_user_agent_list
    import capo_workmail.types.mobile_device_access_rule_description
    import capo_workmail.types.mobile_device_access_rule_effect
    import capo_workmail.types.mobile_device_access_rule_id
    import capo_workmail.types.mobile_device_access_rule_name
    import capo_workmail.types.timestamp


class MobileDeviceAccessRule(TypedDict, closed=True):
    mobile_device_access_rule_id: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_id.MobileDeviceAccessRuleId"
    ]
    """<p>The ID assigned to a mobile access rule.</p>"""
    name: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_name.MobileDeviceAccessRuleName"
    ]
    """<p>The name of a mobile access rule.</p>"""
    description: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_description.MobileDeviceAccessRuleDescription"
    ]
    """<p>The description of a mobile access rule.</p>"""
    effect: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_effect.MobileDeviceAccessRuleEffect"
    ]
    """<p>The effect of the rule when it matches. Allowed values are <code>ALLOW</code> or <code>DENY</code>.</p>"""
    device_types: NotRequired["capo_workmail.types.device_type_list.DeviceTypeList"]
    """<p>Device types that a rule will match.</p>"""
    not_device_types: NotRequired["capo_workmail.types.device_type_list.DeviceTypeList"]
    """<p>Device types that a rule <b>will not</b> match. All other device types will match.</p>"""
    device_models: NotRequired["capo_workmail.types.device_model_list.DeviceModelList"]
    """<p>Device models that a rule will match.</p>"""
    not_device_models: NotRequired[
        "capo_workmail.types.device_model_list.DeviceModelList"
    ]
    """<p>Device models that a rule <b>will not</b> match. All other device models will match.</p>"""
    device_operating_systems: NotRequired[
        "capo_workmail.types.device_operating_system_list.DeviceOperatingSystemList"
    ]
    """<p>Device operating systems that a rule will match.</p>"""
    not_device_operating_systems: NotRequired[
        "capo_workmail.types.device_operating_system_list.DeviceOperatingSystemList"
    ]
    """<p>Device operating systems that a rule <b>will not</b> match. All other device types will match.</p>"""
    device_user_agents: NotRequired[
        "capo_workmail.types.device_user_agent_list.DeviceUserAgentList"
    ]
    """<p>Device user agents that a rule will match.</p>"""
    not_device_user_agents: NotRequired[
        "capo_workmail.types.device_user_agent_list.DeviceUserAgentList"
    ]
    """<p>Device user agents that a rule <b>will not</b> match. All other device user agents will match.</p>"""
    date_created: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date and time at which an access rule was created.</p>"""
    date_modified: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date and time at which an access rule was modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MobileDeviceAccessRule:
    out: MobileDeviceAccessRule = {}  # type: ignore[typeddict-item]
    if data.get("MobileDeviceAccessRuleId") is not None:
        out["mobile_device_access_rule_id"] = data["MobileDeviceAccessRuleId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Effect") is not None:
        import capo_workmail.types.mobile_device_access_rule_effect

        out["effect"] = (
            capo_workmail.types.mobile_device_access_rule_effect._deserialize_aws_json_1_1(
                data["Effect"]
            )
        )
    if data.get("DeviceTypes") is not None:
        import capo_workmail.types.device_type_list

        out["device_types"] = (
            capo_workmail.types.device_type_list._deserialize_aws_json_1_1(
                data["DeviceTypes"]
            )
        )
    if data.get("NotDeviceTypes") is not None:
        import capo_workmail.types.device_type_list

        out["not_device_types"] = (
            capo_workmail.types.device_type_list._deserialize_aws_json_1_1(
                data["NotDeviceTypes"]
            )
        )
    if data.get("DeviceModels") is not None:
        import capo_workmail.types.device_model_list

        out["device_models"] = (
            capo_workmail.types.device_model_list._deserialize_aws_json_1_1(
                data["DeviceModels"]
            )
        )
    if data.get("NotDeviceModels") is not None:
        import capo_workmail.types.device_model_list

        out["not_device_models"] = (
            capo_workmail.types.device_model_list._deserialize_aws_json_1_1(
                data["NotDeviceModels"]
            )
        )
    if data.get("DeviceOperatingSystems") is not None:
        import capo_workmail.types.device_operating_system_list

        out["device_operating_systems"] = (
            capo_workmail.types.device_operating_system_list._deserialize_aws_json_1_1(
                data["DeviceOperatingSystems"]
            )
        )
    if data.get("NotDeviceOperatingSystems") is not None:
        import capo_workmail.types.device_operating_system_list

        out["not_device_operating_systems"] = (
            capo_workmail.types.device_operating_system_list._deserialize_aws_json_1_1(
                data["NotDeviceOperatingSystems"]
            )
        )
    if data.get("DeviceUserAgents") is not None:
        import capo_workmail.types.device_user_agent_list

        out["device_user_agents"] = (
            capo_workmail.types.device_user_agent_list._deserialize_aws_json_1_1(
                data["DeviceUserAgents"]
            )
        )
    if data.get("NotDeviceUserAgents") is not None:
        import capo_workmail.types.device_user_agent_list

        out["not_device_user_agents"] = (
            capo_workmail.types.device_user_agent_list._deserialize_aws_json_1_1(
                data["NotDeviceUserAgents"]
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
    return out
