"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#TestCaseRun``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.failure
    import capo_iotdeviceadvisor.types.log_url
    import capo_iotdeviceadvisor.types.status
    import capo_iotdeviceadvisor.types.test_case_definition_name
    import capo_iotdeviceadvisor.types.test_case_scenarios_list
    import capo_iotdeviceadvisor.types.timestamp
    import capo_iotdeviceadvisor.types.uuid
    import capo_iotdeviceadvisor.types.warnings


class TestCaseRun(TypedDict, closed=True):
    test_case_run_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Provides the test case run ID.</p>"""
    test_case_definition_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Provides the test case run definition ID.</p>"""
    test_case_definition_name: NotRequired[
        "capo_iotdeviceadvisor.types.test_case_definition_name.TestCaseDefinitionName"
    ]
    """<p>Provides the test case run definition name.</p>"""
    status: NotRequired["capo_iotdeviceadvisor.types.status.Status"]
    """<p>Provides the test case run status. Status is one of the following:</p> <ul> <li> <p> <code>PASS</code>: Test passed.</p> </li> <li> <p> <code>FAIL</code>: Test failed.</p> </li> <li> <p> <code>PENDING</code>: Test has not started running but is scheduled.</p> </li> <li> <p> <code>RUNNING</code>: Test is running.</p> </li> <li> <p> <code>STOPPING</code>: Test is performing cleanup steps. You will see this status only if you stop a suite run.</p> </li> <li> <p> <code>STOPPED</code> Test is stopped. You will see this status only if you stop a suite run.</p> </li> <li> <p> <code>PASS_WITH_WARNINGS</code>: Test passed with warnings.</p> </li> <li> <p> <code>ERORR</code>: Test faced an error when running due to an internal issue.</p> </li> </ul>"""
    start_time: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Provides test case run start time.</p>"""
    end_time: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Provides test case run end time.</p>"""
    log_url: NotRequired["capo_iotdeviceadvisor.types.log_url.LogUrl"]
    """<p>Provides test case run log URL.</p>"""
    warnings: NotRequired["capo_iotdeviceadvisor.types.warnings.Warnings"]
    """<p>Provides test case run warnings.</p>"""
    failure: NotRequired["capo_iotdeviceadvisor.types.failure.Failure"]
    """<p>Provides test case run failure result.</p>"""
    test_scenarios: NotRequired[
        "capo_iotdeviceadvisor.types.test_case_scenarios_list.TestCaseScenariosList"
    ]
    """<p> Provides the test scenarios for the test case run. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestCaseRun:
    out: TestCaseRun = {}  # type: ignore[typeddict-item]
    if data.get("testCaseRunId") is not None:
        out["test_case_run_id"] = data["testCaseRunId"]
    if data.get("testCaseDefinitionId") is not None:
        out["test_case_definition_id"] = data["testCaseDefinitionId"]
    if data.get("testCaseDefinitionName") is not None:
        out["test_case_definition_name"] = data["testCaseDefinitionName"]
    if data.get("status") is not None:
        import capo_iotdeviceadvisor.types.status

        out["status"] = capo_iotdeviceadvisor.types.status._deserialize_json(
            data["status"]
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
    if data.get("logUrl") is not None:
        out["log_url"] = data["logUrl"]
    if data.get("warnings") is not None:
        out["warnings"] = data["warnings"]
    if data.get("failure") is not None:
        out["failure"] = data["failure"]
    if data.get("testScenarios") is not None:
        import capo_iotdeviceadvisor.types.test_case_scenarios_list

        out["test_scenarios"] = (
            capo_iotdeviceadvisor.types.test_case_scenarios_list._deserialize_json(
                data["testScenarios"]
            )
        )
    return out
