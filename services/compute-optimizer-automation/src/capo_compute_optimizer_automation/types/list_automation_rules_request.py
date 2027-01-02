"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListAutomationRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.filter_list
    import capo_compute_optimizer_automation.types.next_token


class ListAutomationRulesRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_compute_optimizer_automation.types.filter_list.FilterList"
    ]
    """<p> The filters to apply to the list of automation rules. </p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of automation rules to return in a single response. If you don't specify a value, the default is 100.</p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p>A token used for pagination to retrieve the next set of results when the response is truncated.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListAutomationRulesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_compute_optimizer_automation.types.filter_list

        out["filters"] = (
            capo_compute_optimizer_automation.types.filter_list._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListAutomationRulesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_compute_optimizer_automation.types.filter_list

        out["filters"] = (
            capo_compute_optimizer_automation.types.filter_list._serialize_cbor(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
