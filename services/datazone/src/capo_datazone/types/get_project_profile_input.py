"""Generated from Smithy shape ``com.amazonaws.datazone#GetProjectProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.project_profile_id


class GetProjectProfileInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain.</p>"""
    identifier: "capo_datazone.types.project_profile_id.ProjectProfileId"
    """<p>The ID of the project profile.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProjectProfileInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProjectProfileInput:
    out: GetProjectProfileInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
