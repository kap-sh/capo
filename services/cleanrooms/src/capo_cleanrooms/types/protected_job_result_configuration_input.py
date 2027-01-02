"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobResultConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_output_configuration_input


class ProtectedJobResultConfigurationInput(TypedDict, closed=True):
    output_configuration: "capo_cleanrooms.types.protected_job_output_configuration_input.ProtectedJobOutputConfigurationInput"
    """<p> The output configuration for a protected job result.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProtectedJobResultConfigurationInput) -> dict:
    out: dict = {}
    import capo_cleanrooms.types.protected_job_output_configuration_input

    out["outputConfiguration"] = (
        capo_cleanrooms.types.protected_job_output_configuration_input._serialize_json(
            value["output_configuration"]
        )
    )
    return out
