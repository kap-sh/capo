"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#TestCaseRuns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.test_case_run

TestCaseRuns: TypeAlias = list["capo_iotdeviceadvisor.types.test_case_run.TestCaseRun"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TestCaseRuns:
    import capo_iotdeviceadvisor.types.test_case_run

    out: TestCaseRuns = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotdeviceadvisor.types.test_case_run.deserialize_json(item))
    return out
