"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListRecommendedActionSummariesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.next_token
    import capo_compute_optimizer_automation.types.organizational_unit_ids
    import capo_compute_optimizer_automation.types.recommended_action_filter_list


class ListRecommendedActionSummariesRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_compute_optimizer_automation.types.recommended_action_filter_list.RecommendedActionFilterList"
    ]
    """<p>A list of filters to apply when retrieving recommended action summaries. Filters can be based on resource type, action type, account ID, and other criteria.</p>"""
    organizational_unit_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
    ]
    """<p> The organizational unit (OU) or organization root IDs to use to filter the results. The response includes recommended action summaries for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. </p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of recommended action summaries to return in a single response. If you don't specify a value, the default is 100.</p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListRecommendedActionSummariesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_compute_optimizer_automation.types.recommended_action_filter_list

        out["filters"] = (
            capo_compute_optimizer_automation.types.recommended_action_filter_list._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organizational_unit_ids._serialize_aws_json_1_0(
                value["organizational_unit_ids"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListRecommendedActionSummariesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_compute_optimizer_automation.types.recommended_action_filter_list

        out["filters"] = (
            capo_compute_optimizer_automation.types.recommended_action_filter_list._serialize_cbor(
                value["filters"]
            )
        )
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organizational_unit_ids._serialize_cbor(
                value["organizational_unit_ids"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
