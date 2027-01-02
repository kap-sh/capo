"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#StopSuiteRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.uuid


class StopSuiteRunRequest(TypedDict, closed=True):
    suite_definition_id: "capo_iotdeviceadvisor.types.uuid.UUID"
    """<p>Suite definition ID of the test suite run to be stopped.</p>"""
    suite_run_id: "capo_iotdeviceadvisor.types.uuid.UUID"
    """<p>Suite run ID of the test suite run to be stopped.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopSuiteRunRequest) -> dict:
    out: dict = {}
    return out
