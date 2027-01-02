"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EventDescriptionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.event_description_list
    import capo_elastic_beanstalk.types.token


class EventDescriptionsMessage(TypedDict, closed=True):
    events: NotRequired[
        "capo_elastic_beanstalk.types.event_description_list.EventDescriptionList"
    ]
    """<p> A list of <a>EventDescription</a>. </p>"""
    next_token: NotRequired["capo_elastic_beanstalk.types.token.Token"]
    """<p> If returned, this indicates that there are more results to obtain. Use this token in the next <a>DescribeEvents</a> call to get the next batch of events. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventDescriptionsMessage:
    out: EventDescriptionsMessage = {}  # type: ignore[typeddict-item]
    child_events = el.find("Events")
    if child_events is not None:
        import capo_elastic_beanstalk.types.event_description_list

        out["events"] = (
            capo_elastic_beanstalk.types.event_description_list._deserialize_query(
                child_events
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
