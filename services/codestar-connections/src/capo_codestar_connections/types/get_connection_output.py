"""Generated from Smithy shape ``com.amazonaws.codestarconnections#GetConnectionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_connections.types.connection


class GetConnectionOutput(TypedDict, closed=True):
    connection: NotRequired["capo_codestar_connections.types.connection.Connection"]
    """<p>The connection details, such as status, owner, and provider type.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetConnectionOutput:
    out: GetConnectionOutput = {}  # type: ignore[typeddict-item]
    if data.get("Connection") is not None:
        import capo_codestar_connections.types.connection

        out["connection"] = (
            capo_codestar_connections.types.connection._deserialize_aws_json_1_0(
                data["Connection"]
            )
        )
    return out
