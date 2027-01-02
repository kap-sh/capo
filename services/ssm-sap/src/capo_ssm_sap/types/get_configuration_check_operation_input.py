"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetConfigurationCheckOperationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation_id


class GetConfigurationCheckOperationInput(TypedDict, closed=True):
    operation_id: "capo_ssm_sap.types.operation_id.OperationId"
    """<p>The ID of the configuration check operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfigurationCheckOperationInput) -> dict:
    out: dict = {}
    out["OperationId"] = value["operation_id"]
    return out
