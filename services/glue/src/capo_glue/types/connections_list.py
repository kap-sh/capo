"""Generated from Smithy shape ``com.amazonaws.glue#ConnectionsList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connection_string_list


class ConnectionsList(TypedDict, closed=True):
    connections: NotRequired[
        "capo_glue.types.connection_string_list.ConnectionStringList"
    ]
    """<p>A list of connections used by the job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionsList) -> dict:
    out: dict = {}
    if "connections" in value:
        import capo_glue.types.connection_string_list

        out["Connections"] = (
            capo_glue.types.connection_string_list._serialize_aws_json_1_1(
                value["connections"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ConnectionsList:
    out: ConnectionsList = {}  # type: ignore[typeddict-item]
    if data.get("Connections") is not None:
        import capo_glue.types.connection_string_list

        out["connections"] = (
            capo_glue.types.connection_string_list._deserialize_aws_json_1_1(
                data["Connections"]
            )
        )
    return out
