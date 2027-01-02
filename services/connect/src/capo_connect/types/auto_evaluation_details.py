"""Generated from Smithy shape ``com.amazonaws.connect#AutoEvaluationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.auto_evaluation_status
    import capo_connect.types.boolean


class AutoEvaluationDetails(TypedDict, closed=True):
    auto_evaluation_enabled: "capo_connect.types.boolean.Boolean"
    """<p>Whether automated evaluation is enabled.</p>"""
    auto_evaluation_status: NotRequired[
        "capo_connect.types.auto_evaluation_status.AutoEvaluationStatus"
    ]
    """<p>The status of the contact auto-evaluation. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoEvaluationDetails:
    out: AutoEvaluationDetails = {}  # type: ignore[typeddict-item]
    if data.get("AutoEvaluationEnabled") is not None:
        out["auto_evaluation_enabled"] = data["AutoEvaluationEnabled"]
    else:
        out["auto_evaluation_enabled"] = False
    if data.get("AutoEvaluationStatus") is not None:
        import capo_connect.types.auto_evaluation_status

        out["auto_evaluation_status"] = (
            capo_connect.types.auto_evaluation_status._deserialize_json(
                data["AutoEvaluationStatus"]
            )
        )
    return out
