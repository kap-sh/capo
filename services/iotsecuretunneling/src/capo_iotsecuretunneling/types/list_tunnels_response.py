"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#ListTunnelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.next_token
    import capo_iotsecuretunneling.types.tunnel_summary_list


class ListTunnelsResponse(TypedDict, closed=True):
    tunnel_summaries: NotRequired[
        "capo_iotsecuretunneling.types.tunnel_summary_list.TunnelSummaryList"
    ]
    """<p>A short description of the tunnels in an Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_iotsecuretunneling.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or null if there are no additional results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTunnelsResponse:
    out: ListTunnelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("tunnelSummaries") is not None:
        import capo_iotsecuretunneling.types.tunnel_summary_list

        out["tunnel_summaries"] = (
            capo_iotsecuretunneling.types.tunnel_summary_list._deserialize_aws_json_1_1(
                data["tunnelSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
