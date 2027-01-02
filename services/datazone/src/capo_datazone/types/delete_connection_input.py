"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteConnectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.connection_id
    import capo_datazone.types.domain_id


class DeleteConnectionInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where the connection is deleted.</p>"""
    identifier: "capo_datazone.types.connection_id.ConnectionId"
    """<p>The ID of the connection that is deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConnectionInput) -> dict:
    out: dict = {}
    return out
