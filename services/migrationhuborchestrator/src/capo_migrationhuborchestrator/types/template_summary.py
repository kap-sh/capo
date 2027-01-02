"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#TemplateSummary``."""

from typing_extensions import NotRequired, TypedDict


class TemplateSummary(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The ID of the template.</p>"""
    name: NotRequired["str"]
    """<p>The name of the template.</p>"""
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the template.</p>"""
    description: NotRequired["str"]
    """<p>The description of the template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateSummary:
    out: TemplateSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
