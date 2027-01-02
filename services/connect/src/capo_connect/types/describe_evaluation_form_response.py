"""Generated from Smithy shape ``com.amazonaws.connect#DescribeEvaluationFormResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form


class DescribeEvaluationFormResponse(TypedDict, closed=True):
    evaluation_form: "capo_connect.types.evaluation_form.EvaluationForm"
    """<p>Information about the evaluation form.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeEvaluationFormResponse:
    out: DescribeEvaluationFormResponse = {}  # type: ignore[typeddict-item]
    if data.get("EvaluationForm") is not None:
        import capo_connect.types.evaluation_form

        out["evaluation_form"] = capo_connect.types.evaluation_form._deserialize_json(
            data["EvaluationForm"]
        )
    else:
        raise DeserializationError(
            "DescribeEvaluationFormResponse.evaluation_form required"
        )
    return out
