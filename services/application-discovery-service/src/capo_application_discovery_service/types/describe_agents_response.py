"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DescribeAgentsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.agents_info
    import capo_application_discovery_service.types.next_token


class DescribeAgentsResponse(TypedDict, closed=True):
    agents_info: NotRequired[
        "capo_application_discovery_service.types.agents_info.AgentsInfo"
    ]
    """<p>Lists agents or the collector by ID or lists all agents/collectors associated with your user, if you did not specify an agent/collector ID. The output includes agent/collector IDs, IP addresses, media access control (MAC) addresses, agent/collector health, host name where the agent/collector resides, and the version number of each agent/collector.</p>"""
    next_token: NotRequired[
        "capo_application_discovery_service.types.next_token.NextToken"
    ]
    """<p>Token to retrieve the next set of results. For example, if you specified 100 IDs for <code>DescribeAgentsRequest$agentIds</code> but set <code>DescribeAgentsRequest$maxResults</code> to 10, you received a set of 10 results along with this token. Use this token in the next query to retrieve the next set of 10.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAgentsResponse:
    out: DescribeAgentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentsInfo") is not None:
        import capo_application_discovery_service.types.agents_info

        out["agents_info"] = (
            capo_application_discovery_service.types.agents_info._deserialize_aws_json_1_1(
                data["agentsInfo"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: DescribeAgentsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agents_info" in value:
        import capo_application_discovery_service.types.agents_info

        out["agents_info"] = (
            capo_application_discovery_service.types.agents_info._redact_sensitive(
                value["agents_info"]
            )
        )
    return out
