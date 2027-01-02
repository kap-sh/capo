"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetBlueprintsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint_names
    import capo_glue.types.blueprints


class BatchGetBlueprintsResponse(TypedDict, closed=True):
    blueprints: NotRequired["capo_glue.types.blueprints.Blueprints"]
    """<p>Returns a list of blueprint as a <code>Blueprints</code> object.</p>"""
    missing_blueprints: NotRequired["capo_glue.types.blueprint_names.BlueprintNames"]
    """<p>Returns a list of <code>BlueprintNames</code> that were not found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetBlueprintsResponse:
    out: BatchGetBlueprintsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blueprints") is not None:
        import capo_glue.types.blueprints

        out["blueprints"] = capo_glue.types.blueprints._deserialize_aws_json_1_1(
            data["Blueprints"]
        )
    if data.get("MissingBlueprints") is not None:
        import capo_glue.types.blueprint_names

        out["missing_blueprints"] = (
            capo_glue.types.blueprint_names._deserialize_aws_json_1_1(
                data["MissingBlueprints"]
            )
        )
    return out
