"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteProjectInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.project_id


class DeleteProjectInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the project is deleted.</p>"""
    identifier: "capo_datazone.types.project_id.ProjectId"
    """<p>The identifier of the project that is to be deleted.</p>"""
    skip_deletion_check: NotRequired["bool"]
    """<p>Specifies the optional flag to delete all child entities within the project.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProjectInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProjectInput:
    out: DeleteProjectInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("skipDeletionCheck") is not None:
        out["skip_deletion_check"] = data["skipDeletionCheck"]
    return out
