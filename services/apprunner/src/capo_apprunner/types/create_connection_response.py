"""Generated from Smithy shape ``com.amazonaws.apprunner#CreateConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_apprunner.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apprunner.types.connection


class CreateConnectionResponse(TypedDict, closed=True):
    connection: "capo_apprunner.types.connection.Connection"
    """<p>A description of the App Runner connection that's created by this request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateConnectionResponse:
    out: CreateConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connection") is not None:
        import capo_apprunner.types.connection

        out["connection"] = capo_apprunner.types.connection._deserialize_aws_json_1_0(
            data["Connection"]
        )
    else:
        raise DeserializationError("CreateConnectionResponse.connection required")
    return out
