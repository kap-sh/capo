"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksSensitiveInformationUsage``."""

from typing_extensions import TypedDict


class GuardrailChecksSensitiveInformationUsage(TypedDict, closed=True):
    text_units: "int"
    """<p>The number of text units consumed by the sensitive information check.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailChecksSensitiveInformationUsage:
    out: GuardrailChecksSensitiveInformationUsage = {}  # type: ignore[typeddict-item]
    if data.get("textUnits") is not None:
        out["text_units"] = data["textUnits"]
    else:
        out["text_units"] = 0
    return out
