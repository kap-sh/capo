"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#GetSuiteRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.amazon_resource_name
    import capo_iotdeviceadvisor.types.error_reason
    import capo_iotdeviceadvisor.types.suite_definition_version
    import capo_iotdeviceadvisor.types.suite_run_configuration
    import capo_iotdeviceadvisor.types.suite_run_status
    import capo_iotdeviceadvisor.types.tag_map
    import capo_iotdeviceadvisor.types.test_result
    import capo_iotdeviceadvisor.types.timestamp
    import capo_iotdeviceadvisor.types.uuid


class GetSuiteRunResponse(TypedDict, closed=True):
    suite_definition_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Suite definition ID for the test suite run.</p>"""
    suite_definition_version: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_version.SuiteDefinitionVersion"
    ]
    """<p>Suite definition version for the test suite run.</p>"""
    suite_run_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Suite run ID for the test suite run.</p>"""
    suite_run_arn: NotRequired[
        "capo_iotdeviceadvisor.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The ARN of the suite run.</p>"""
    suite_run_configuration: NotRequired[
        "capo_iotdeviceadvisor.types.suite_run_configuration.SuiteRunConfiguration"
    ]
    """<p>Suite run configuration for the test suite run.</p>"""
    test_result: NotRequired["capo_iotdeviceadvisor.types.test_result.TestResult"]
    """<p>Test results for the test suite run.</p>"""
    start_time: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the test suite run started.</p>"""
    end_time: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the test suite run ended.</p>"""
    status: NotRequired["capo_iotdeviceadvisor.types.suite_run_status.SuiteRunStatus"]
    """<p>Status for the test suite run.</p>"""
    error_reason: NotRequired["capo_iotdeviceadvisor.types.error_reason.ErrorReason"]
    """<p>Error reason for any test suite run failure.</p>"""
    tags: NotRequired["capo_iotdeviceadvisor.types.tag_map.TagMap"]
    """<p>The tags attached to the suite run.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSuiteRunResponse:
    out: GetSuiteRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("suiteDefinitionId") is not None:
        out["suite_definition_id"] = data["suiteDefinitionId"]
    if data.get("suiteDefinitionVersion") is not None:
        out["suite_definition_version"] = data["suiteDefinitionVersion"]
    if data.get("suiteRunId") is not None:
        out["suite_run_id"] = data["suiteRunId"]
    if data.get("suiteRunArn") is not None:
        out["suite_run_arn"] = data["suiteRunArn"]
    if data.get("suiteRunConfiguration") is not None:
        import capo_iotdeviceadvisor.types.suite_run_configuration

        out["suite_run_configuration"] = (
            capo_iotdeviceadvisor.types.suite_run_configuration._deserialize_json(
                data["suiteRunConfiguration"]
            )
        )
    if data.get("testResult") is not None:
        import capo_iotdeviceadvisor.types.test_result

        out["test_result"] = capo_iotdeviceadvisor.types.test_result._deserialize_json(
            data["testResult"]
        )
    if data.get("startTime") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["start_time"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["end_time"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["endTime"]
        )
    if data.get("status") is not None:
        import capo_iotdeviceadvisor.types.suite_run_status

        out["status"] = capo_iotdeviceadvisor.types.suite_run_status._deserialize_json(
            data["status"]
        )
    if data.get("errorReason") is not None:
        out["error_reason"] = data["errorReason"]
    if data.get("tags") is not None:
        import capo_iotdeviceadvisor.types.tag_map

        out["tags"] = capo_iotdeviceadvisor.types.tag_map._deserialize_json(
            data["tags"]
        )
    return out
