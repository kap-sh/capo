"""Generated from Smithy shape ``com.amazonaws.glue#ListBlueprintsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint_names
    import capo_glue.types.generic_string


class ListBlueprintsResponse(TypedDict, closed=True):
    blueprints: NotRequired["capo_glue.types.blueprint_names.BlueprintNames"]
    """<p>List of names of blueprints in the account.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if not all blueprint names have been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListBlueprintsResponse:
    out: ListBlueprintsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blueprints") is not None:
        import capo_glue.types.blueprint_names

        out["blueprints"] = capo_glue.types.blueprint_names._deserialize_aws_json_1_1(
            data["Blueprints"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
