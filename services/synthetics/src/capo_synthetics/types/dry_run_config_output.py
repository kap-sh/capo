"""Generated from Smithy shape ``com.amazonaws.synthetics#DryRunConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.string
    import capo_synthetics.types.uuid


class DryRunConfigOutput(TypedDict, closed=True):
    dry_run_id: NotRequired["capo_synthetics.types.uuid.UUID"]
    """<p>The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information about the dry run.</p>"""
    last_dry_run_execution_status: NotRequired["capo_synthetics.types.string.String"]
    """<p>Returns the last execution status for a canary's dry run.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DryRunConfigOutput:
    out: DryRunConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("DryRunId") is not None:
        out["dry_run_id"] = data["DryRunId"]
    if data.get("LastDryRunExecutionStatus") is not None:
        out["last_dry_run_execution_status"] = data["LastDryRunExecutionStatus"]
    return out
