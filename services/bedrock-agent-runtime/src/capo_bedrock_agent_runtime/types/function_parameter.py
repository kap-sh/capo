"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FunctionParameter``."""

from typing_extensions import NotRequired, TypedDict


class FunctionParameter(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the parameter.</p>"""
    type: NotRequired["str"]
    """<p>The data type of the parameter.</p>"""
    value: NotRequired["str"]
    """<p>The value of the parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FunctionParameter:
    out: FunctionParameter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
