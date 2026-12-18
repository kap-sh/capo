"""Generated from Smithy shape ``com.amazonaws.workdocs#DeleteDocumentVersionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.authentication_header_type
    import capo_workdocs.types.boolean_type
    import capo_workdocs.types.document_version_id_type
    import capo_workdocs.types.resource_id_type


class DeleteDocumentVersionRequest(TypedDict, closed=True):
    authentication_token: NotRequired[
        "capo_workdocs.types.authentication_header_type.AuthenticationHeaderType"
    ]
    """<p>Amazon WorkDocs authentication token. Not required when using Amazon Web Services administrator credentials to access the API.</p>"""
    document_id: "capo_workdocs.types.resource_id_type.ResourceIdType"
    """<p>The ID of the document associated with the version being deleted.</p>"""
    version_id: "capo_workdocs.types.document_version_id_type.DocumentVersionIdType"
    """<p>The ID of the version being deleted.</p>"""
    delete_prior_versions: "capo_workdocs.types.boolean_type.BooleanType"
    """<p>Deletes all versions of a document prior to the current version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDocumentVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDocumentVersionRequest:
    out: DeleteDocumentVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
    else:
        out["document_id"] = ""
    if data.get("VersionId") is not None:
        out["version_id"] = data["VersionId"]
    else:
        out["version_id"] = ""
    if data.get("DeletePriorVersions") is not None:
        out["delete_prior_versions"] = data["DeletePriorVersions"]
    else:
        out["delete_prior_versions"] = False
    return out


def redact_sensitive(value: DeleteDocumentVersionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication_token" in value:
        out["authentication_token"] = "*** Sensitive Data Redacted ***"
    return out
