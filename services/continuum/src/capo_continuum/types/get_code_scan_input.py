"""Generated from Smithy shape ``com.amazonaws.continuum#GetCodeScanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_id
    import capo_continuum.types.scan_run_id


class GetCodeScanInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    scan_run_id: "capo_continuum.types.scan_run_id.ScanRunId"
    """<p>The identifier of the scan Run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCodeScanInput) -> dict:
    out: dict = {}
    return out
