"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListPolicyEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.policy_event_type_list


class ListPolicyEventsRequest(TypedDict, closed=True):
    policy_arn: "capo_resiliencehubv2.types.arn.Arn"
    event_types: NotRequired[
        "capo_resiliencehubv2.types.policy_event_type_list.PolicyEventTypeList"
    ]
    """<p>The type of events to include in the results.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The start time for filtering events.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The end time for filtering events.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListPolicyEventsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPolicyEventsRequest:
    out: ListPolicyEventsRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("eventTypes") is not None:
        import capo_resiliencehubv2.types.policy_event_type_list

        out["event_types"] = (
            capo_resiliencehubv2.types.policy_event_type_list.deserialize_json(
                data["eventTypes"]
            )
        )
    if data.get("startTime") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["start_time"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["end_time"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["endTime"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
