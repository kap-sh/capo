"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#SuiteRunsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.suite_run_information

SuiteRunsList: TypeAlias = list[
    "capo_iotdeviceadvisor.types.suite_run_information.SuiteRunInformation"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SuiteRunsList:
    import capo_iotdeviceadvisor.types.suite_run_information

    out: SuiteRunsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotdeviceadvisor.types.suite_run_information.deserialize_json(item)
        )
    return out
