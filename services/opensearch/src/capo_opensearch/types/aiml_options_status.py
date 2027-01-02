"""Generated from Smithy shape ``com.amazonaws.opensearch#AIMLOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.aiml_options_output
    import capo_opensearch.types.option_status


class AIMLOptionsStatus(TypedDict, closed=True):
    options: NotRequired["capo_opensearch.types.aiml_options_output.AIMLOptionsOutput"]
    """<p>Machine learning options on the specified domain.</p>"""
    status: NotRequired["capo_opensearch.types.option_status.OptionStatus"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AIMLOptionsStatus:
    out: AIMLOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.aiml_options_output

        out["options"] = capo_opensearch.types.aiml_options_output._deserialize_json(
            data["Options"]
        )
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    return out
