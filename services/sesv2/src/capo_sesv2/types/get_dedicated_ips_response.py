"""Generated from Smithy shape ``com.amazonaws.sesv2#GetDedicatedIpsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dedicated_ip_list
    import capo_sesv2.types.next_token


class GetDedicatedIpsResponse(TypedDict, closed=True):
    dedicated_ips: NotRequired["capo_sesv2.types.dedicated_ip_list.DedicatedIpList"]
    """<p>A list of dedicated IP addresses that are associated with your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional dedicated IP addresses to list. To view additional addresses, issue another request to <code>GetDedicatedIps</code>, passing this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDedicatedIpsResponse:
    out: GetDedicatedIpsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DedicatedIps") is not None:
        import capo_sesv2.types.dedicated_ip_list

        out["dedicated_ips"] = capo_sesv2.types.dedicated_ip_list._deserialize_json(
            data["DedicatedIps"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
