"""Generated from Smithy shape ``com.amazonaws.configservice#PutEvaluationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.evaluations


class PutEvaluationsResponse(TypedDict, closed=True):
    failed_evaluations: NotRequired["capo_config_service.types.evaluations.Evaluations"]
    """<p>Requests that failed because of a client or server error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutEvaluationsResponse:
    out: PutEvaluationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedEvaluations") is not None:
        import capo_config_service.types.evaluations

        out["failed_evaluations"] = (
            capo_config_service.types.evaluations._deserialize_aws_json_1_1(
                data["FailedEvaluations"]
            )
        )
    return out
