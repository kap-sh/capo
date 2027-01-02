"""Generated from Smithy shape ``com.amazonaws.glue#GetBlueprintResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint


class GetBlueprintResponse(TypedDict, closed=True):
    blueprint: NotRequired["capo_glue.types.blueprint.Blueprint"]
    """<p>Returns a <code>Blueprint</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBlueprintResponse:
    out: GetBlueprintResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blueprint") is not None:
        import capo_glue.types.blueprint

        out["blueprint"] = capo_glue.types.blueprint._deserialize_aws_json_1_1(
            data["Blueprint"]
        )
    return out
