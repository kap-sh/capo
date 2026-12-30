"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#TestCaseScenariosList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.test_case_scenario

TestCaseScenariosList: TypeAlias = list[
    "capo_iotdeviceadvisor.types.test_case_scenario.TestCaseScenario"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TestCaseScenariosList:
    import capo_iotdeviceadvisor.types.test_case_scenario

    out: TestCaseScenariosList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotdeviceadvisor.types.test_case_scenario.deserialize_json(item)
        )
    return out
