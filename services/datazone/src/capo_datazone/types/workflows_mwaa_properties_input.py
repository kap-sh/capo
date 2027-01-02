"""Generated from Smithy shape ``com.amazonaws.datazone#WorkflowsMwaaPropertiesInput``."""

from typing_extensions import NotRequired, TypedDict


class WorkflowsMwaaPropertiesInput(TypedDict, closed=True):
    mwaa_environment_name: NotRequired["str"]
    """<p>The MWAA environment name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowsMwaaPropertiesInput) -> dict:
    out: dict = {}
    if "mwaa_environment_name" in value:
        out["mwaaEnvironmentName"] = value["mwaa_environment_name"]
    return out
