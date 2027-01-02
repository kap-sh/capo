"""Generated from Smithy shape ``com.amazonaws.glue#GetBlueprintRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint_run


class GetBlueprintRunResponse(TypedDict, closed=True):
    blueprint_run: NotRequired["capo_glue.types.blueprint_run.BlueprintRun"]
    """<p>Returns a <code>BlueprintRun</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBlueprintRunResponse:
    out: GetBlueprintRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintRun") is not None:
        import capo_glue.types.blueprint_run

        out["blueprint_run"] = capo_glue.types.blueprint_run._deserialize_aws_json_1_1(
            data["BlueprintRun"]
        )
    return out
