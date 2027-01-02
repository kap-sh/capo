"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseBlueprintsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_blueprint_list
    import capo_lightsail.types.string


class GetRelationalDatabaseBlueprintsResult(TypedDict, closed=True):
    blueprints: NotRequired[
        "capo_lightsail.types.relational_database_blueprint_list.RelationalDatabaseBlueprintList"
    ]
    """<p>An object describing the result of your get relational database blueprints request.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetRelationalDatabaseBlueprints</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseBlueprintsResult:
    out: GetRelationalDatabaseBlueprintsResult = {}  # type: ignore[typeddict-item]
    if data.get("blueprints") is not None:
        import capo_lightsail.types.relational_database_blueprint_list

        out["blueprints"] = (
            capo_lightsail.types.relational_database_blueprint_list._deserialize_aws_json_1_1(
                data["blueprints"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
