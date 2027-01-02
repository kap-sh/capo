"""Generated from Smithy shape ``com.amazonaws.eks#ClientStat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.integer
    import capo_eks.types.string
    import capo_eks.types.timestamp


class ClientStat(TypedDict, closed=True):
    user_agent: NotRequired["capo_eks.types.string.String"]
    """<p>The user agent of the Kubernetes client using the deprecated resource.</p>"""
    number_of_requests_last30_days: "capo_eks.types.integer.Integer"
    """<p>The number of requests from the Kubernetes client seen over the last 30 days.</p>"""
    last_request_time: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The timestamp of the last request seen from the Kubernetes client.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClientStat:
    out: ClientStat = {}  # type: ignore[typeddict-item]
    if data.get("userAgent") is not None:
        out["user_agent"] = data["userAgent"]
    if data.get("numberOfRequestsLast30Days") is not None:
        out["number_of_requests_last30_days"] = data["numberOfRequestsLast30Days"]
    else:
        out["number_of_requests_last30_days"] = 0
    if data.get("lastRequestTime") is not None:
        import capo_eks.types.timestamp

        out["last_request_time"] = capo_eks.types.timestamp._deserialize_json(
            data["lastRequestTime"]
        )
    return out
