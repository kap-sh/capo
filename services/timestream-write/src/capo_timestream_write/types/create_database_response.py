"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#CreateDatabaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.database


class CreateDatabaseResponse(TypedDict, closed=True):
    database: NotRequired["capo_timestream_write.types.database.Database"]
    """<p>The newly created Timestream database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateDatabaseResponse:
    out: CreateDatabaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("Database") is not None:
        import capo_timestream_write.types.database

        out["database"] = (
            capo_timestream_write.types.database._deserialize_aws_json_1_0(
                data["Database"]
            )
        )
    return out
