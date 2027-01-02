"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#SuiteRunInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.suite_definition_name
    import capo_iotdeviceadvisor.types.suite_definition_version
    import capo_iotdeviceadvisor.types.suite_run_result_count
    import capo_iotdeviceadvisor.types.suite_run_status
    import capo_iotdeviceadvisor.types.timestamp
    import capo_iotdeviceadvisor.types.uuid


class SuiteRunInformation(TypedDict, closed=True):
    suite_definition_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Suite definition ID of the suite run.</p>"""
    suite_definition_version: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_version.SuiteDefinitionVersion"
    ]
    """<p>Suite definition version of the suite run.</p>"""
    suite_definition_name: NotRequired[
        "capo_iotdeviceadvisor.types.suite_definition_name.SuiteDefinitionName"
    ]
    """<p>Suite definition name of the suite run.</p>"""
    suite_run_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Suite run ID of the suite run.</p>"""
    created_at: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the suite run was created.</p>"""
    started_at: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the suite run was started.</p>"""
    end_at: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Date (in Unix epoch time) when the suite run ended.</p>"""
    status: NotRequired["capo_iotdeviceadvisor.types.suite_run_status.SuiteRunStatus"]
    """<p>Status of the suite run.</p>"""
    passed: NotRequired[
        "capo_iotdeviceadvisor.types.suite_run_result_count.SuiteRunResultCount"
    ]
    """<p>Number of test cases that passed in the suite run.</p>"""
    failed: NotRequired[
        "capo_iotdeviceadvisor.types.suite_run_result_count.SuiteRunResultCount"
    ]
    """<p>Number of test cases that failed in the suite run.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuiteRunInformation:
    out: SuiteRunInformation = {}  # type: ignore[typeddict-item]
    if data.get("suiteDefinitionId") is not None:
        out["suite_definition_id"] = data["suiteDefinitionId"]
    if data.get("suiteDefinitionVersion") is not None:
        out["suite_definition_version"] = data["suiteDefinitionVersion"]
    if data.get("suiteDefinitionName") is not None:
        out["suite_definition_name"] = data["suiteDefinitionName"]
    if data.get("suiteRunId") is not None:
        out["suite_run_id"] = data["suiteRunId"]
    if data.get("createdAt") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["created_at"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("startedAt") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["started_at"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["startedAt"]
        )
    if data.get("endAt") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["end_at"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["endAt"]
        )
    if data.get("status") is not None:
        import capo_iotdeviceadvisor.types.suite_run_status

        out["status"] = capo_iotdeviceadvisor.types.suite_run_status._deserialize_json(
            data["status"]
        )
    if data.get("passed") is not None:
        out["passed"] = data["passed"]
    if data.get("failed") is not None:
        out["failed"] = data["failed"]
    return out
