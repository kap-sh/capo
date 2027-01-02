"""Generated from Smithy shape ``com.amazonaws.machinelearning#DeleteRealtimeEndpointInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.entity_id


class DeleteRealtimeEndpointInput(TypedDict, closed=True):
    ml_model_id: "capo_machine_learning.types.entity_id.EntityId"
    """<p>The ID assigned to the <code>MLModel</code> during creation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteRealtimeEndpointInput) -> dict:
    out: dict = {}
    out["MLModelId"] = value["ml_model_id"]
    return out
