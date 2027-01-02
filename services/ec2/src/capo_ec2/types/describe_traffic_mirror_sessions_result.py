"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTrafficMirrorSessionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.traffic_mirror_session_set


class DescribeTrafficMirrorSessionsResult(TypedDict, closed=True):
    traffic_mirror_sessions: NotRequired[
        "capo_ec2.types.traffic_mirror_session_set.TrafficMirrorSessionSet"
    ]
    """<p>Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described. Alternatively, you can filter the results.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. The value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeTrafficMirrorSessionsResult:
    out: DescribeTrafficMirrorSessionsResult = {}  # type: ignore[typeddict-item]
    child_traffic_mirror_sessions = el.find("trafficMirrorSessionSet")
    if child_traffic_mirror_sessions is not None:
        import capo_ec2.types.traffic_mirror_session_set

        out["traffic_mirror_sessions"] = (
            capo_ec2.types.traffic_mirror_session_set._deserialize_ec2_query(
                child_traffic_mirror_sessions
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
