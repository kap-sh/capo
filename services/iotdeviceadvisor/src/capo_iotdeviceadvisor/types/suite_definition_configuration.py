"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#SuiteDefinitionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.amazon_resource_name
    import capo_iotdeviceadvisor.types.device_under_test_list
    import capo_iotdeviceadvisor.types.intended_for_qualification_boolean
    import capo_iotdeviceadvisor.types.is_long_duration_test_boolean
    import capo_iotdeviceadvisor.types.protocol
    import capo_iotdeviceadvisor.types.root_group
    import capo_iotdeviceadvisor.types.suite_definition_name


class SuiteDefinitionConfiguration(TypedDict, closed=True):
    suite_definition_name: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_name.SuiteDefinitionName"
    ]
    """<p>Gets the suite definition name. This is a required parameter.</p>"""
    devices: NotRequired[
        "capo_iotdeviceadvisor.types.device_under_test_list.DeviceUnderTestList"
    ]
    """<p>Gets the devices configured.</p>"""
    intended_for_qualification: NotRequired[
        "capo_iotdeviceadvisor.types.intended_for_qualification_boolean.IntendedForQualificationBoolean"
    ]
    """<p>Gets the tests intended for qualification in a suite.</p>"""
    is_long_duration_test: NotRequired[
        "capo_iotdeviceadvisor.types.is_long_duration_test_boolean.IsLongDurationTestBoolean"
    ]
    """<p>Verifies if the test suite is a long duration test.</p>"""
    root_group: NotRequired["capo_iotdeviceadvisor.types.root_group.RootGroup"]
    """<p>Gets the test suite root group. This is a required parameter. For updating or creating the latest qualification suite, if <code>intendedForQualification</code> is set to true, <code>rootGroup</code> can be an empty string. If <code>intendedForQualification</code> is false, <code>rootGroup</code> cannot be an empty string. If <code>rootGroup</code> is empty, and <code>intendedForQualification</code> is set to true, all the qualification tests are included, and the configuration is default.</p> <p> For a qualification suite, the minimum length is 0, and the maximum is 2048. For a non-qualification suite, the minimum length is 1, and the maximum is 2048. </p>"""
    device_permission_role_arn: NotRequired[
        "capo_iotdeviceadvisor.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>Gets the device permission ARN. This is a required parameter.</p>"""
    protocol: NotRequired["capo_iotdeviceadvisor.types.protocol.Protocol"]
    """<p>Sets the MQTT protocol that is configured in the suite definition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SuiteDefinitionConfiguration) -> dict:
    out: dict = {}
    if "suite_definition_name" in value:
        out["suiteDefinitionName"] = value["suite_definition_name"]
    if "devices" in value:
        import capo_iotdeviceadvisor.types.device_under_test_list

        out["devices"] = (
            capo_iotdeviceadvisor.types.device_under_test_list._serialize_json(
                value["devices"]
            )
        )
    if "intended_for_qualification" in value:
        out["intendedForQualification"] = value["intended_for_qualification"]
    if "is_long_duration_test" in value:
        out["isLongDurationTest"] = value["is_long_duration_test"]
    if "root_group" in value:
        out["rootGroup"] = value["root_group"]
    if "device_permission_role_arn" in value:
        out["devicePermissionRoleArn"] = value["device_permission_role_arn"]
    if "protocol" in value:
        import capo_iotdeviceadvisor.types.protocol

        out["protocol"] = capo_iotdeviceadvisor.types.protocol._serialize_json(
            value["protocol"]
        )
    return out


def _deserialize_json(data: dict) -> SuiteDefinitionConfiguration:
    out: SuiteDefinitionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("suiteDefinitionName") is not None:
        out["suite_definition_name"] = data["suiteDefinitionName"]
    if data.get("devices") is not None:
        import capo_iotdeviceadvisor.types.device_under_test_list

        out["devices"] = (
            capo_iotdeviceadvisor.types.device_under_test_list._deserialize_json(
                data["devices"]
            )
        )
    if data.get("intendedForQualification") is not None:
        out["intended_for_qualification"] = data["intendedForQualification"]
    if data.get("isLongDurationTest") is not None:
        out["is_long_duration_test"] = data["isLongDurationTest"]
    if data.get("rootGroup") is not None:
        out["root_group"] = data["rootGroup"]
    if data.get("devicePermissionRoleArn") is not None:
        out["device_permission_role_arn"] = data["devicePermissionRoleArn"]
    if data.get("protocol") is not None:
        import capo_iotdeviceadvisor.types.protocol

        out["protocol"] = capo_iotdeviceadvisor.types.protocol._deserialize_json(
            data["protocol"]
        )
    return out
