"""Generated from Smithy shape ``com.amazonaws.glue#RunStatementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.integer_value


class RunStatementResponse(TypedDict, closed=True):
    id: "capo_glue.types.integer_value.IntegerValue"
    """<p>Returns the Id of the statement that was run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RunStatementResponse:
    out: RunStatementResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = 0
    return out
