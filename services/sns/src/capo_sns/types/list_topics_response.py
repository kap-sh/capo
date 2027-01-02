"""Generated from Smithy shape ``com.amazonaws.sns#ListTopicsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.next_token
    import capo_sns.types.topics_list


class ListTopicsResponse(TypedDict, closed=True):
    topics: NotRequired["capo_sns.types.topics_list.TopicsList"]
    """<p>A list of topic ARNs.</p>"""
    next_token: NotRequired["capo_sns.types.next_token.nextToken"]
    """<p>Token to pass along to the next <code>ListTopics</code> request. This element is returned if there are additional topics to retrieve.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListTopicsResponse:
    out: ListTopicsResponse = {}  # type: ignore[typeddict-item]
    child_topics = el.find("Topics")
    if child_topics is not None:
        import capo_sns.types.topics_list

        out["topics"] = capo_sns.types.topics_list._deserialize_query(child_topics)
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
