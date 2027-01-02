"""Generated from Smithy shape ``com.amazonaws.configservice#StartResourceEvaluationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.resource_evaluation_id


class StartResourceEvaluationResponse(TypedDict, closed=True):
    resource_evaluation_id: NotRequired[
        "capo_config_service.types.resource_evaluation_id.ResourceEvaluationId"
    ]
    """<p>A unique ResourceEvaluationId that is associated with a single execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartResourceEvaluationResponse:
    out: StartResourceEvaluationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceEvaluationId") is not None:
        out["resource_evaluation_id"] = data["ResourceEvaluationId"]
    return out
