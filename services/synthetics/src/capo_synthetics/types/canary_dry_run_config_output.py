"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryDryRunConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.uuid


class CanaryDryRunConfigOutput(TypedDict, closed=True):
    dry_run_id: NotRequired["capo_synthetics.types.uuid.UUID"]
    """<p>The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information about the dry run.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CanaryDryRunConfigOutput:
    out: CanaryDryRunConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("DryRunId") is not None:
        out["dry_run_id"] = data["DryRunId"]
    return out
