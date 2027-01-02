"""Generated from Smithy shape ``com.amazonaws.glue#CreateConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connection_status


class CreateConnectionResponse(TypedDict, closed=True):
    create_connection_status: NotRequired[
        "capo_glue.types.connection_status.ConnectionStatus"
    ]
    """<p>The status of the connection creation request. The request can take some time for certain authentication types, for example when creating an OAuth connection with token exchange over VPC.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateConnectionResponse:
    out: CreateConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreateConnectionStatus") is not None:
        import capo_glue.types.connection_status

        out["create_connection_status"] = (
            capo_glue.types.connection_status._deserialize_aws_json_1_1(
                data["CreateConnectionStatus"]
            )
        )
    return out
