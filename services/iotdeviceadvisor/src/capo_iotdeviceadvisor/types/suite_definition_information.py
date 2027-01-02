"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#SuiteDefinitionInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.device_under_test_list
    import capo_iotdeviceadvisor.types.intended_for_qualification_boolean
    import capo_iotdeviceadvisor.types.is_long_duration_test_boolean
    import capo_iotdeviceadvisor.types.protocol
    import capo_iotdeviceadvisor.types.suite_definition_name
    import capo_iotdeviceadvisor.types.timestamp
    import capo_iotdeviceadvisor.types.uuid


class SuiteDefinitionInformation(TypedDict, closed=True):
    suite_definition_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Suite definition ID of the test suite.</p>"""
    suite_definition_name: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_name.SuiteDefinitionName"
    ]
    """<p>Suite name of the test suite.</p>"""
    default_devices: NotRequired[
        "capo_iotdeviceadvisor.types.device_under_test_list.DeviceUnderTestList"
    ]
    """<p>Specifies the devices that are under test for the test suite.</p>"""
    intended_for_qualification: NotRequired[
        "capo_iotdeviceadvisor.types.intended_for_qualification_boolean.IntendedForQualificationBoolean"
    ]
    """<p>Specifies if the test suite is intended for qualification.</p>"""
    is_long_duration_test: NotRequired[
        "capo_iotdeviceadvisor.types.is_long_duration_test_boolean.IsLongDurationTestBoolean"
    ]
    """<p>Verifies if the test suite is a long duration test.</p>"""
    protocol: NotRequired["capo_iotdeviceadvisor.types.protocol.Protocol"]
    """<p>Gets the MQTT protocol that is configured in the suite definition.</p>"""
    created_at: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the test suite was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuiteDefinitionInformation:
    out: SuiteDefinitionInformation = {}  # type: ignore[typeddict-item]
    if data.get("suiteDefinitionId") is not None:
        out["suite_definition_id"] = data["suiteDefinitionId"]
    if data.get("suiteDefinitionName") is not None:
        out["suite_definition_name"] = data["suiteDefinitionName"]
    if data.get("defaultDevices") is not None:
        import capo_iotdeviceadvisor.types.device_under_test_list

        out["default_devices"] = (
            capo_iotdeviceadvisor.types.device_under_test_list._deserialize_json(
                data["defaultDevices"]
            )
        )
    if data.get("intendedForQualification") is not None:
        out["intended_for_qualification"] = data["intendedForQualification"]
    if data.get("isLongDurationTest") is not None:
        out["is_long_duration_test"] = data["isLongDurationTest"]
    if data.get("protocol") is not None:
        import capo_iotdeviceadvisor.types.protocol

        out["protocol"] = capo_iotdeviceadvisor.types.protocol._deserialize_json(
            data["protocol"]
        )
    if data.get("createdAt") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["created_at"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    return out
