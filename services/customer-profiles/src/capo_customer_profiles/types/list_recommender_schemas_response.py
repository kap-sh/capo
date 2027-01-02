"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListRecommenderSchemasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.recommender_schema_summary_list
    import capo_customer_profiles.types.token


class ListRecommenderSchemasResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>A token to retrieve the next page of results. Null if there are no more results to retrieve.</p>"""
    recommender_schemas: NotRequired[
        "capo_customer_profiles.types.recommender_schema_summary_list.RecommenderSchemaSummaryList"
    ]
    """<p>A list of recommender schemas and their properties in the specified domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecommenderSchemasResponse:
    out: ListRecommenderSchemasResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RecommenderSchemas") is not None:
        import capo_customer_profiles.types.recommender_schema_summary_list

        out["recommender_schemas"] = (
            capo_customer_profiles.types.recommender_schema_summary_list._deserialize_json(
                data["RecommenderSchemas"]
            )
        )
    return out
