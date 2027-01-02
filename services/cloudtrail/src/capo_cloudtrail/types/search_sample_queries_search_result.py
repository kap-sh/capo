"""Generated from Smithy shape ``com.amazonaws.cloudtrail#SearchSampleQueriesSearchResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.sample_query_description
    import capo_cloudtrail.types.sample_query_name
    import capo_cloudtrail.types.sample_query_relevance
    import capo_cloudtrail.types.sample_query_sql


class SearchSampleQueriesSearchResult(TypedDict, closed=True):
    name: NotRequired["capo_cloudtrail.types.sample_query_name.SampleQueryName"]
    """<p> The name of a sample query. </p>"""
    description: NotRequired[
        "capo_cloudtrail.types.sample_query_description.SampleQueryDescription"
    ]
    """<p> A longer description of a sample query. </p>"""
    sql: NotRequired["capo_cloudtrail.types.sample_query_sql.SampleQuerySQL"]
    """<p> The SQL code of the sample query. </p>"""
    relevance: "capo_cloudtrail.types.sample_query_relevance.SampleQueryRelevance"
    """<p> A value between 0 and 1 indicating the similarity between the search phrase and result. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchSampleQueriesSearchResult:
    out: SearchSampleQueriesSearchResult = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("SQL") is not None:
        out["sql"] = data["SQL"]
    if data.get("Relevance") is not None:
        out["relevance"] = float(data["Relevance"])
    else:
        out["relevance"] = 0
    return out
