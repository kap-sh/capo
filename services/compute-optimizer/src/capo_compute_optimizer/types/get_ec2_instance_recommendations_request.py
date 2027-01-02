"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#GetEC2InstanceRecommendationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.account_ids
    import capo_compute_optimizer.types.filters
    import capo_compute_optimizer.types.instance_arns
    import capo_compute_optimizer.types.max_results
    import capo_compute_optimizer.types.next_token
    import capo_compute_optimizer.types.recommendation_preferences


class GetEC2InstanceRecommendationsRequest(TypedDict, closed=True):
    instance_arns: NotRequired[
        "capo_compute_optimizer.types.instance_arns.InstanceArns"
    ]
    """<p>The Amazon Resource Name (ARN) of the instances for which to return recommendations.</p>"""
    next_token: NotRequired["capo_compute_optimizer.types.next_token.NextToken"]
    """<p>The token to advance to the next page of instance recommendations.</p>"""
    max_results: NotRequired["capo_compute_optimizer.types.max_results.MaxResults"]
    """<p>The maximum number of instance recommendations to return with a single request.</p> <p>To retrieve the remaining results, make another request with the returned <code>nextToken</code> value.</p>"""
    filters: NotRequired["capo_compute_optimizer.types.filters.Filters"]
    """<p>An array of objects to specify a filter that returns a more specific list of instance recommendations.</p>"""
    account_ids: NotRequired["capo_compute_optimizer.types.account_ids.AccountIds"]
    """<p>The ID of the Amazon Web Services account for which to return instance recommendations.</p> <p>If your account is the management account of an organization, use this parameter to specify the member account for which you want to return instance recommendations.</p> <p>Only one account ID can be specified per request.</p>"""
    recommendation_preferences: NotRequired[
        "capo_compute_optimizer.types.recommendation_preferences.RecommendationPreferences"
    ]
    """<p>An object to specify the preferences for the Amazon EC2 instance recommendations to return in the response.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetEC2InstanceRecommendationsRequest) -> dict:
    out: dict = {}
    if "instance_arns" in value:
        import capo_compute_optimizer.types.instance_arns

        out["instanceArns"] = (
            capo_compute_optimizer.types.instance_arns._serialize_aws_json_1_0(
                value["instance_arns"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "filters" in value:
        import capo_compute_optimizer.types.filters

        out["filters"] = capo_compute_optimizer.types.filters._serialize_aws_json_1_0(
            value["filters"]
        )
    if "account_ids" in value:
        import capo_compute_optimizer.types.account_ids

        out["accountIds"] = (
            capo_compute_optimizer.types.account_ids._serialize_aws_json_1_0(
                value["account_ids"]
            )
        )
    if "recommendation_preferences" in value:
        import capo_compute_optimizer.types.recommendation_preferences

        out["recommendationPreferences"] = (
            capo_compute_optimizer.types.recommendation_preferences._serialize_aws_json_1_0(
                value["recommendation_preferences"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetEC2InstanceRecommendationsRequest) -> dict:
    out: dict = {}
    if "instance_arns" in value:
        import capo_compute_optimizer.types.instance_arns

        out["instanceArns"] = (
            capo_compute_optimizer.types.instance_arns._serialize_cbor(
                value["instance_arns"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "filters" in value:
        import capo_compute_optimizer.types.filters

        out["filters"] = capo_compute_optimizer.types.filters._serialize_cbor(
            value["filters"]
        )
    if "account_ids" in value:
        import capo_compute_optimizer.types.account_ids

        out["accountIds"] = capo_compute_optimizer.types.account_ids._serialize_cbor(
            value["account_ids"]
        )
    if "recommendation_preferences" in value:
        import capo_compute_optimizer.types.recommendation_preferences

        out["recommendationPreferences"] = (
            capo_compute_optimizer.types.recommendation_preferences._serialize_cbor(
                value["recommendation_preferences"]
            )
        )
    return out
