"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#GetRecommendationsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize_runtime.types.arn
    import capo_personalize_runtime.types.context
    import capo_personalize_runtime.types.filter_values
    import capo_personalize_runtime.types.item_id
    import capo_personalize_runtime.types.metadata_columns
    import capo_personalize_runtime.types.num_results
    import capo_personalize_runtime.types.promotion_list
    import capo_personalize_runtime.types.user_id


class GetRecommendationsRequest(TypedDict, closed=True):
    campaign_arn: NotRequired["capo_personalize_runtime.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the campaign to use for getting recommendations.</p>"""
    item_id: NotRequired["capo_personalize_runtime.types.item_id.ItemID"]
    """<p>The item ID to provide recommendations for.</p> <p>Required for <code>RELATED_ITEMS</code> recipe type.</p>"""
    user_id: NotRequired["capo_personalize_runtime.types.user_id.UserID"]
    """<p>The user ID to provide recommendations for.</p> <p>Required for <code>USER_PERSONALIZATION</code> recipe type.</p>"""
    num_results: NotRequired["capo_personalize_runtime.types.num_results.NumResults"]
    """<p>The number of results to return. The default is 25. If you are including metadata in recommendations, the maximum is 50. Otherwise, the maximum is 500.</p>"""
    context: NotRequired["capo_personalize_runtime.types.context.Context"]
    """<p>The contextual metadata to use when getting recommendations. Contextual metadata includes any interaction information that might be relevant when getting a user's recommendations, such as the user's current location or device type.</p>"""
    filter_arn: NotRequired["capo_personalize_runtime.types.arn.Arn"]
    """<p>The ARN of the filter to apply to the returned recommendations. For more information, see <a href="https://docs.aws.amazon.com/personalize/latest/dg/filter.html">Filtering Recommendations</a>.</p> <p>When using this parameter, be sure the filter resource is <code>ACTIVE</code>.</p>"""
    filter_values: NotRequired[
        "capo_personalize_runtime.types.filter_values.FilterValues"
    ]
    """<p>The values to use when filtering recommendations. For each placeholder parameter in your filter expression, provide the parameter name (in matching case) as a key and the filter value(s) as the corresponding value. Separate multiple values for one parameter with a comma. </p> <p>For filter expressions that use an <code>INCLUDE</code> element to include items, you must provide values for all parameters that are defined in the expression. For filters with expressions that use an <code>EXCLUDE</code> element to exclude items, you can omit the <code>filter-values</code>.In this case, Amazon Personalize doesn't use that portion of the expression to filter recommendations.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/personalize/latest/dg/filter.html">Filtering recommendations and user segments</a>.</p>"""
    recommender_arn: NotRequired["capo_personalize_runtime.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the recommender to use to get recommendations. Provide a recommender ARN if you created a Domain dataset group with a recommender for a domain use case.</p>"""
    promotions: NotRequired[
        "capo_personalize_runtime.types.promotion_list.PromotionList"
    ]
    """<p>The promotions to apply to the recommendation request. A promotion defines additional business rules that apply to a configurable subset of recommended items.</p>"""
    metadata_columns: NotRequired[
        "capo_personalize_runtime.types.metadata_columns.MetadataColumns"
    ]
    """<p>If you enabled metadata in recommendations when you created or updated the campaign or recommender, specify the metadata columns from your Items dataset to include in item recommendations. The map key is <code>ITEMS</code> and the value is a list of column names from your Items dataset. The maximum number of columns you can provide is 10.</p> <p> For information about enabling metadata for a campaign, see <a href="https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html#create-campaign-return-metadata">Enabling metadata in recommendations for a campaign</a>. For information about enabling metadata for a recommender, see <a href="https://docs.aws.amazon.com/personalize/latest/dg/creating-recommenders.html#create-recommender-return-metadata">Enabling metadata in recommendations for a recommender</a>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRecommendationsRequest) -> dict:
    out: dict = {}
    if "campaign_arn" in value:
        out["campaignArn"] = value["campaign_arn"]
    if "item_id" in value:
        out["itemId"] = value["item_id"]
    if "user_id" in value:
        out["userId"] = value["user_id"]
    if "num_results" in value:
        out["numResults"] = value["num_results"]
    if "context" in value:
        import capo_personalize_runtime.types.context

        out["context"] = capo_personalize_runtime.types.context._serialize_json(
            value["context"]
        )
    if "filter_arn" in value:
        out["filterArn"] = value["filter_arn"]
    if "filter_values" in value:
        import capo_personalize_runtime.types.filter_values

        out["filterValues"] = (
            capo_personalize_runtime.types.filter_values._serialize_json(
                value["filter_values"]
            )
        )
    if "recommender_arn" in value:
        out["recommenderArn"] = value["recommender_arn"]
    if "promotions" in value:
        import capo_personalize_runtime.types.promotion_list

        out["promotions"] = (
            capo_personalize_runtime.types.promotion_list._serialize_json(
                value["promotions"]
            )
        )
    if "metadata_columns" in value:
        import capo_personalize_runtime.types.metadata_columns

        out["metadataColumns"] = (
            capo_personalize_runtime.types.metadata_columns._serialize_json(
                value["metadata_columns"]
            )
        )
    return out


def _redact_sensitive(value: GetRecommendationsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "context" in value:
        import capo_personalize_runtime.types.context

        out["context"] = capo_personalize_runtime.types.context._redact_sensitive(
            value["context"]
        )
    if "filter_values" in value:
        import capo_personalize_runtime.types.filter_values

        out["filter_values"] = (
            capo_personalize_runtime.types.filter_values._redact_sensitive(
                value["filter_values"]
            )
        )
    if "promotions" in value:
        import capo_personalize_runtime.types.promotion_list

        out["promotions"] = (
            capo_personalize_runtime.types.promotion_list._redact_sensitive(
                value["promotions"]
            )
        )
    return out
