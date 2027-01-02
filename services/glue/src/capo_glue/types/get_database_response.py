"""Generated from Smithy shape ``com.amazonaws.glue#GetDatabaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.database


class GetDatabaseResponse(TypedDict, closed=True):
    database: NotRequired["capo_glue.types.database.Database"]
    """<p>The definition of the specified database in the Data Catalog.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDatabaseResponse:
    out: GetDatabaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("Database") is not None:
        import capo_glue.types.database

        out["database"] = capo_glue.types.database._deserialize_aws_json_1_1(
            data["Database"]
        )
    return out
