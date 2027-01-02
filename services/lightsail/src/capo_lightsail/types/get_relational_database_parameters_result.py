"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseParametersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_parameter_list
    import capo_lightsail.types.string


class GetRelationalDatabaseParametersResult(TypedDict, closed=True):
    parameters: NotRequired[
        "capo_lightsail.types.relational_database_parameter_list.RelationalDatabaseParameterList"
    ]
    """<p>An object describing the result of your get relational database parameters request.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetRelationalDatabaseParameters</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseParametersResult:
    out: GetRelationalDatabaseParametersResult = {}  # type: ignore[typeddict-item]
    if data.get("parameters") is not None:
        import capo_lightsail.types.relational_database_parameter_list

        out["parameters"] = (
            capo_lightsail.types.relational_database_parameter_list._deserialize_aws_json_1_1(
                data["parameters"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
