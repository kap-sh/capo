"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxDatabaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.database_name
    import capo_finspace.types.environment_id


class GetKxDatabaseRequest(TypedDict, closed=True):
    environment_id: "capo_finspace.types.environment_id.EnvironmentId"
    """<p>A unique identifier for the kdb environment.</p>"""
    database_name: "capo_finspace.types.database_name.DatabaseName"
    """<p>The name of the kdb database.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetKxDatabaseRequest) -> dict:
    out: dict = {}
    return out
