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
def serialize_json(value: GetCodeScanInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCodeScanInput:
    out: GetCodeScanInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("scanRunId") is not None:
        out["scan_run_id"] = data["scanRunId"]
    else:
        out["scan_run_id"] = ""
    return out
