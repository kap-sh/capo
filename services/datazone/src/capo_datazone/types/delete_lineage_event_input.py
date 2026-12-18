"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteLineageEventInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.lineage_event_identifier


class DeleteLineageEventInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain.</p>"""
    identifier: "capo_datazone.types.lineage_event_identifier.LineageEventIdentifier"
    """<p>The ID of the lineage event.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLineageEventInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteLineageEventInput:
    out: DeleteLineageEventInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
