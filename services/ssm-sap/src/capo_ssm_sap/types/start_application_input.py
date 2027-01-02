"""Generated from Smithy shape ``com.amazonaws.ssmsap#StartApplicationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application_id


class StartApplicationInput(TypedDict, closed=True):
    application_id: "capo_ssm_sap.types.application_id.ApplicationId"
    """<p>The ID of the application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartApplicationInput) -> dict:
    out: dict = {}
    out["ApplicationId"] = value["application_id"]
    return out
