"""Generated from Smithy shape ``com.amazonaws.workdocs#GetDocumentPathRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.authentication_header_type
    import capo_workdocs.types.field_names_type
    import capo_workdocs.types.id_type
    import capo_workdocs.types.limit_type
    import capo_workdocs.types.page_marker_type


class GetDocumentPathRequest(TypedDict, closed=True):
    authentication_token: NotRequired[
        "capo_workdocs.types.authentication_header_type.AuthenticationHeaderType"
    ]
    """<p>Amazon WorkDocs authentication token. Not required when using Amazon Web Services administrator credentials to access the API.</p>"""
    document_id: "capo_workdocs.types.id_type.IdType"
    """<p>The ID of the document.</p>"""
    limit: NotRequired["capo_workdocs.types.limit_type.LimitType"]
    """<p>The maximum number of levels in the hierarchy to return.</p>"""
    fields: NotRequired["capo_workdocs.types.field_names_type.FieldNamesType"]
    """<p>A comma-separated list of values. Specify <code>NAME</code> to include the names of the parent folders.</p>"""
    marker: NotRequired["capo_workdocs.types.page_marker_type.PageMarkerType"]
    """<p>This value is not supported.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDocumentPathRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDocumentPathRequest:
    out: GetDocumentPathRequest = {}  # type: ignore[typeddict-item]
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
    else:
        out["document_id"] = ""
    if data.get("Limit") is not None:
        out["limit"] = data["Limit"]
    if data.get("Fields") is not None:
        out["fields"] = data["Fields"]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out


def redact_sensitive(value: GetDocumentPathRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication_token" in value:
        out["authentication_token"] = "*** Sensitive Data Redacted ***"
    return out
