"""Generated from Smithy shape ``com.amazonaws.athena#GetDatabaseOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.database


class GetDatabaseOutput(TypedDict, closed=True):
    database: NotRequired["capo_athena.types.database.Database"]
    """<p>The database returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDatabaseOutput:
    out: GetDatabaseOutput = {}  # type: ignore[typeddict-item]
    if data.get("Database") is not None:
        import capo_athena.types.database

        out["database"] = capo_athena.types.database._deserialize_json(data["Database"])
    return out
