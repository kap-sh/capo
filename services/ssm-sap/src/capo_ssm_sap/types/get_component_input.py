"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetComponentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application_id
    import capo_ssm_sap.types.component_id


class GetComponentInput(TypedDict, closed=True):
    application_id: "capo_ssm_sap.types.application_id.ApplicationId"
    """<p>The ID of the application.</p>"""
    component_id: "capo_ssm_sap.types.component_id.ComponentId"
    """<p>The ID of the component.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetComponentInput) -> dict:
    out: dict = {}
    out["ApplicationId"] = value["application_id"]
    out["ComponentId"] = value["component_id"]
    return out
