"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormAutoEvaluationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean


class EvaluationFormAutoEvaluationConfiguration(TypedDict, closed=True):
    enabled: "capo_connect.types.boolean.Boolean"
    """<p>When automated evaluation is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormAutoEvaluationConfiguration) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    return out


def _deserialize_json(data: dict) -> EvaluationFormAutoEvaluationConfiguration:
    out: EvaluationFormAutoEvaluationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    return out
