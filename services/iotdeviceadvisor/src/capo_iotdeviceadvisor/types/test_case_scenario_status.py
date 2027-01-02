"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#TestCaseScenarioStatus``."""

from typing import Literal, TypeAlias, cast

TestCaseScenarioStatus: TypeAlias = Literal[
    "PASS",
    "FAIL",
    "CANCELED",
    "PENDING",
    "RUNNING",
    "STOPPING",
    "STOPPED",
    "PASS_WITH_WARNINGS",
    "ERROR",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> TestCaseScenarioStatus:
    return cast(TestCaseScenarioStatus, data)
