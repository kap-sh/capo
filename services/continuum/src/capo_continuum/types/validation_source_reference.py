"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationSourceReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.validation_diagram_node_id
    import capo_continuum.types.validation_line_number
    import capo_continuum.types.validation_source_excerpt
    import capo_continuum.types.validation_source_path


class ValidationSourceReference(TypedDict, closed=True):
    node_id: "capo_continuum.types.validation_diagram_node_id.ValidationDiagramNodeId"
    """<p>The diagram node supported by these lines.</p>"""
    path: "capo_continuum.types.validation_source_path.ValidationSourcePath"
    """<p>File relative to the validation workspace root.</p>"""
    start_line: "capo_continuum.types.validation_line_number.ValidationLineNumber"
    """<p>First line, one-based and inclusive.</p>"""
    end_line: NotRequired[
        "capo_continuum.types.validation_line_number.ValidationLineNumber"
    ]
    """<p>Last line, inclusive. Absent means one line.</p>"""
    excerpt: "capo_continuum.types.validation_source_excerpt.ValidationSourceExcerpt"
    """<p>Exact source text read by the runtime, apart from secret redaction.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationSourceReference) -> dict:
    out: dict = {}
    out["nodeId"] = value["node_id"]
    out["path"] = value["path"]
    out["startLine"] = value["start_line"]
    if "end_line" in value:
        out["endLine"] = value["end_line"]
    out["excerpt"] = value["excerpt"]
    return out


def deserialize_json(data: dict) -> ValidationSourceReference:
    out: ValidationSourceReference = {}  # type: ignore[typeddict-item]
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    else:
        out["node_id"] = ""
    if data.get("path") is not None:
        out["path"] = data["path"]
    else:
        out["path"] = ""
    if data.get("startLine") is not None:
        out["start_line"] = data["startLine"]
    else:
        out["start_line"] = 0
    if data.get("endLine") is not None:
        out["end_line"] = data["endLine"]
    if data.get("excerpt") is not None:
        out["excerpt"] = data["excerpt"]
    else:
        out["excerpt"] = ""
    return out
