"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseBundlesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_bundle_list
    import capo_lightsail.types.string


class GetRelationalDatabaseBundlesResult(TypedDict, closed=True):
    bundles: NotRequired[
        "capo_lightsail.types.relational_database_bundle_list.RelationalDatabaseBundleList"
    ]
    """<p>An object describing the result of your get relational database bundles request.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetRelationalDatabaseBundles</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseBundlesResult:
    out: GetRelationalDatabaseBundlesResult = {}  # type: ignore[typeddict-item]
    if data.get("bundles") is not None:
        import capo_lightsail.types.relational_database_bundle_list

        out["bundles"] = (
            capo_lightsail.types.relational_database_bundle_list._deserialize_aws_json_1_1(
                data["bundles"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
