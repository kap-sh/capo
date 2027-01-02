"""Generated from Smithy shape ``com.amazonaws.glue#LineageTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connection_name


class LineageTarget(TypedDict, closed=True):
    connection_name: "capo_glue.types.connection_name.ConnectionName"
    """<p>The name of the connection to use to connect to the lineage source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LineageTarget) -> dict:
    out: dict = {}
    out["ConnectionName"] = value["connection_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> LineageTarget:
    out: LineageTarget = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionName") is not None:
        out["connection_name"] = data["ConnectionName"]
    else:
        out["connection_name"] = ""
    return out
