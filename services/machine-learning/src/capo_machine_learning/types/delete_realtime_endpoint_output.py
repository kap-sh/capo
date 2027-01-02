"""Generated from Smithy shape ``com.amazonaws.machinelearning#DeleteRealtimeEndpointOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.entity_id
    import capo_machine_learning.types.realtime_endpoint_info


class DeleteRealtimeEndpointOutput(TypedDict, closed=True):
    ml_model_id: NotRequired["capo_machine_learning.types.entity_id.EntityId"]
    """<p>A user-supplied ID that uniquely identifies the <code>MLModel</code>. This value should be identical to the value of the <code>MLModelId</code> in the request.</p>"""
    realtime_endpoint_info: NotRequired[
        "capo_machine_learning.types.realtime_endpoint_info.RealtimeEndpointInfo"
    ]
    """<p>The endpoint information of the <code>MLModel</code> </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteRealtimeEndpointOutput:
    out: DeleteRealtimeEndpointOutput = {}  # type: ignore[typeddict-item]
    if data.get("MLModelId") is not None:
        out["ml_model_id"] = data["MLModelId"]
    if data.get("RealtimeEndpointInfo") is not None:
        import capo_machine_learning.types.realtime_endpoint_info

        out["realtime_endpoint_info"] = (
            capo_machine_learning.types.realtime_endpoint_info._deserialize_aws_json_1_1(
                data["RealtimeEndpointInfo"]
            )
        )
    return out
