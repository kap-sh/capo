"""Generated from Smithy shape ``com.amazonaws.odb#GetDbServerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.db_server


class GetDbServerOutput(TypedDict, closed=True):
    db_server: NotRequired["capo_odb.types.db_server.DbServer"]
    """<p>The details of the requested database server.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetDbServerOutput:
    out: GetDbServerOutput = {}  # type: ignore[typeddict-item]
    if data.get("dbServer") is not None:
        import capo_odb.types.db_server

        out["db_server"] = capo_odb.types.db_server._deserialize_aws_json_1_0(
            data["dbServer"]
        )
    return out
