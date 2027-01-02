"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListOperationEventsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.next_token
    import capo_ssm_sap.types.operation_event_list


class ListOperationEventsOutput(TypedDict, closed=True):
    operation_events: NotRequired[
        "capo_ssm_sap.types.operation_event_list.OperationEventList"
    ]
    """<p>A returned list of operation events that meet the filter criteria.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOperationEventsOutput:
    out: ListOperationEventsOutput = {}  # type: ignore[typeddict-item]
    if data.get("OperationEvents") is not None:
        import capo_ssm_sap.types.operation_event_list

        out["operation_events"] = (
            capo_ssm_sap.types.operation_event_list._deserialize_json(
                data["OperationEvents"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
