"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetSchemaInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_identifier
    import capo_cleanrooms.types.table_alias


class GetSchemaInput(TypedDict, closed=True):
    collaboration_identifier: (
        "capo_cleanrooms.types.collaboration_identifier.CollaborationIdentifier"
    )
    """<p>A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID.</p>"""
    name: "capo_cleanrooms.types.table_alias.TableAlias"
    """<p>The name of the relation to retrieve the schema for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSchemaInput) -> dict:
    out: dict = {}
    return out
