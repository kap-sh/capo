"""Generated from Smithy shape ``com.amazonaws.qconnect#Annotation``."""

from typing_extensions import NotRequired, TypedDict


class Annotation(TypedDict, closed=True):
    title: NotRequired["str"]
    """<p>The title of the annotation.</p>"""
    destructive_hint: NotRequired["bool"]
    """<p>A hint indicating that the annotation contains potentially destructive content.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Annotation) -> dict:
    out: dict = {}
    if "title" in value:
        out["title"] = value["title"]
    if "destructive_hint" in value:
        out["destructiveHint"] = value["destructive_hint"]
    return out


def _deserialize_json(data: dict) -> Annotation:
    out: Annotation = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("destructiveHint") is not None:
        out["destructive_hint"] = data["destructiveHint"]
    return out
