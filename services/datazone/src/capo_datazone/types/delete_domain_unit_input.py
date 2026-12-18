"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteDomainUnitInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.domain_unit_id


class DeleteDomainUnitInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where you want to delete a domain unit.</p>"""
    identifier: "capo_datazone.types.domain_unit_id.DomainUnitId"
    """<p>The ID of the domain unit that you want to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDomainUnitInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDomainUnitInput:
    out: DeleteDomainUnitInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
