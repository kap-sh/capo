"""Generated from Smithy shape ``com.amazonaws.datazone#WorkflowsMwaaPropertiesOutput``."""

from typing_extensions import NotRequired, TypedDict


class WorkflowsMwaaPropertiesOutput(TypedDict, closed=True):
    mwaa_environment_name: NotRequired["str"]
    """<p>The MWAA environment name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowsMwaaPropertiesOutput:
    out: WorkflowsMwaaPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("mwaaEnvironmentName") is not None:
        out["mwaa_environment_name"] = data["mwaaEnvironmentName"]
    return out
