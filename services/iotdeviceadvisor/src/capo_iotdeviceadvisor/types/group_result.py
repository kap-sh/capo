"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#GroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.group_name
    import capo_iotdeviceadvisor.types.test_case_runs
    import capo_iotdeviceadvisor.types.uuid


class GroupResult(TypedDict, closed=True):
    group_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Group result ID.</p>"""
    group_name: NotRequired["capo_iotdeviceadvisor.types.group_name.GroupName"]
    """<p>Group Result Name.</p>"""
    tests: NotRequired["capo_iotdeviceadvisor.types.test_case_runs.TestCaseRuns"]
    """<p>Tests under Group Result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupResult:
    out: GroupResult = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    if data.get("groupName") is not None:
        out["group_name"] = data["groupName"]
    if data.get("tests") is not None:
        import capo_iotdeviceadvisor.types.test_case_runs

        out["tests"] = capo_iotdeviceadvisor.types.test_case_runs._deserialize_json(
            data["tests"]
        )
    return out
