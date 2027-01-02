"""Generated from Smithy shape ``com.amazonaws.connect#DescribeContactEvaluationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.evaluation
    import capo_connect.types.evaluation_form_content


class DescribeContactEvaluationResponse(TypedDict, closed=True):
    evaluation: "capo_connect.types.evaluation.Evaluation"
    """<p>Information about the evaluation form completed for a specific contact.</p>"""
    evaluation_form: "capo_connect.types.evaluation_form_content.EvaluationFormContent"
    """<p>Information about the evaluation form.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeContactEvaluationResponse:
    out: DescribeContactEvaluationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Evaluation") is not None:
        import capo_connect.types.evaluation

        out["evaluation"] = capo_connect.types.evaluation._deserialize_json(
            data["Evaluation"]
        )
    else:
        raise DeserializationError(
            "DescribeContactEvaluationResponse.evaluation required"
        )
    if data.get("EvaluationForm") is not None:
        import capo_connect.types.evaluation_form_content

        out["evaluation_form"] = (
            capo_connect.types.evaluation_form_content._deserialize_json(
                data["EvaluationForm"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeContactEvaluationResponse.evaluation_form required"
        )
    return out
