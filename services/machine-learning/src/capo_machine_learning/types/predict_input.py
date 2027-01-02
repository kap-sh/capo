"""Generated from Smithy shape ``com.amazonaws.machinelearning#PredictInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.entity_id
    import capo_machine_learning.types.record
    import capo_machine_learning.types.vip_url


class PredictInput(TypedDict, closed=True):
    ml_model_id: "capo_machine_learning.types.entity_id.EntityId"
    """<p>A unique identifier of the <code>MLModel</code>.</p>"""
    record: "capo_machine_learning.types.record.Record"
    predict_endpoint: "capo_machine_learning.types.vip_url.VipURL"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PredictInput) -> dict:
    out: dict = {}
    out["MLModelId"] = value["ml_model_id"]
    import capo_machine_learning.types.record

    out["Record"] = capo_machine_learning.types.record._serialize_aws_json_1_1(
        value["record"]
    )
    out["PredictEndpoint"] = value["predict_endpoint"]
    return out
