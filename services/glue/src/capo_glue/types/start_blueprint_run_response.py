"""Generated from Smithy shape ``com.amazonaws.glue#StartBlueprintRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.id_string


class StartBlueprintRunResponse(TypedDict, closed=True):
    run_id: NotRequired["capo_glue.types.id_string.IdString"]
    """<p>The run ID for this blueprint run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartBlueprintRunResponse:
    out: StartBlueprintRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    return out
