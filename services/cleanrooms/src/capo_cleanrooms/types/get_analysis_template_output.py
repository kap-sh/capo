"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetAnalysisTemplateOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_template


class GetAnalysisTemplateOutput(TypedDict, closed=True):
    analysis_template: "capo_cleanrooms.types.analysis_template.AnalysisTemplate"
    """<p>The analysis template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAnalysisTemplateOutput:
    out: GetAnalysisTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("analysisTemplate") is not None:
        import capo_cleanrooms.types.analysis_template

        out["analysis_template"] = (
            capo_cleanrooms.types.analysis_template._deserialize_json(
                data["analysisTemplate"]
            )
        )
    else:
        raise DeserializationError(
            "GetAnalysisTemplateOutput.analysis_template required"
        )
    return out


def _redact_sensitive(value: GetAnalysisTemplateOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "analysis_template" in value:
        import capo_cleanrooms.types.analysis_template

        out["analysis_template"] = (
            capo_cleanrooms.types.analysis_template._redact_sensitive(
                value["analysis_template"]
            )
        )
    return out
