"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeStackEventsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.stack_events


class DescribeStackEventsOutput(TypedDict, closed=True):
    stack_events: NotRequired["capo_cloudformation.types.stack_events.StackEvents"]
    """<p>A list of <code>StackEvents</code> structures.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>If the output exceeds 1 MB in size, a string that identifies the next page of events. If no additional page exists, this value is null.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeStackEventsOutput:
    out: DescribeStackEventsOutput = {}  # type: ignore[typeddict-item]
    child_stack_events = el.find("StackEvents")
    if child_stack_events is not None:
        import capo_cloudformation.types.stack_events

        out["stack_events"] = capo_cloudformation.types.stack_events._deserialize_query(
            child_stack_events
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
