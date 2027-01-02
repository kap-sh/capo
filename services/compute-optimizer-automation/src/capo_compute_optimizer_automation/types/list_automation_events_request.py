"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListAutomationEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_compute_optimizer_automation.types.automation_event_filter_list
    import capo_compute_optimizer_automation.types.next_token
    import capo_compute_optimizer_automation.types.organizational_unit_ids


class ListAutomationEventsRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_compute_optimizer_automation.types.automation_event_filter_list.AutomationEventFilterList"
    ]
    """<p> The filters to apply to the list of automation events. </p>"""
    organizational_unit_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
    ]
    """<p> The organizational unit (OU) or organization root IDs to use to filter the results. The response includes events for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. </p>"""
    start_time_inclusive: NotRequired["datetime.datetime"]
    """<p> The start of the time range to query for events. </p>"""
    end_time_exclusive: NotRequired["datetime.datetime"]
    """<p> The end of the time range to query for events. </p>"""
    max_results: NotRequired["int"]
    """<p> The maximum number of automation events to return in a single response. If you don't specify a value, the default is 100. </p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p> The token for the next page of results. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListAutomationEventsRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_compute_optimizer_automation.types.automation_event_filter_list

        out["filters"] = (
            capo_compute_optimizer_automation.types.automation_event_filter_list._serialize_aws_json_1_0(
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
    if "start_time_inclusive" in value:
        import capo_compute_optimizer_automation.types._prelude.timestamp

        out["startTimeInclusive"] = (
            capo_compute_optimizer_automation.types._prelude.timestamp._serialize_aws_json_1_0(
                value["start_time_inclusive"]
            )
        )
    if "end_time_exclusive" in value:
        import capo_compute_optimizer_automation.types._prelude.timestamp

        out["endTimeExclusive"] = (
            capo_compute_optimizer_automation.types._prelude.timestamp._serialize_aws_json_1_0(
                value["end_time_exclusive"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListAutomationEventsRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_compute_optimizer_automation.types.automation_event_filter_list

        out["filters"] = (
            capo_compute_optimizer_automation.types.automation_event_filter_list._serialize_cbor(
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
    if "start_time_inclusive" in value:
        import capo_compute_optimizer_automation.types._prelude.timestamp

        out["startTimeInclusive"] = (
            capo_compute_optimizer_automation.types._prelude.timestamp._serialize_cbor(
                value["start_time_inclusive"]
            )
        )
    if "end_time_exclusive" in value:
        import capo_compute_optimizer_automation.types._prelude.timestamp

        out["endTimeExclusive"] = (
            capo_compute_optimizer_automation.types._prelude.timestamp._serialize_cbor(
                value["end_time_exclusive"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
