"""Generated from Smithy shape ``com.amazonaws.workdocs#GetDocumentPathResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.resource_path


class GetDocumentPathResponse(TypedDict, closed=True):
    path: NotRequired["capo_workdocs.types.resource_path.ResourcePath"]
    """<p>The path information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDocumentPathResponse:
    out: GetDocumentPathResponse = {}  # type: ignore[typeddict-item]
    if data.get("Path") is not None:
        import capo_workdocs.types.resource_path

        out["path"] = capo_workdocs.types.resource_path._deserialize_json(data["Path"])
    return out


def _redact_sensitive(value: GetDocumentPathResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "path" in value:
        import capo_workdocs.types.resource_path

        out["path"] = capo_workdocs.types.resource_path._redact_sensitive(value["path"])
    return out
