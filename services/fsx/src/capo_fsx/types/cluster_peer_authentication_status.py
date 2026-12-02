"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeerAuthenticationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer_authentication_in_use
    import capo_fsx.types.cluster_peer_authentication_state


class ClusterPeerAuthenticationStatus(TypedDict, closed=True):
    state: NotRequired[
        "capo_fsx.types.cluster_peer_authentication_state.ClusterPeerAuthenticationState"
    ]
    """<p>The authentication state of the cluster peer relationship.</p>"""
    in_use: NotRequired[
        "capo_fsx.types.cluster_peer_authentication_in_use.ClusterPeerAuthenticationInUse"
    ]
    """<p>The status of the authentication that the cluster peer relationship is using.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ClusterPeerAuthenticationStatus) -> dict:
    out: dict = {}
    if "state" in value:
        out["State"] = value["state"]
    if "in_use" in value:
        out["InUse"] = value["in_use"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ClusterPeerAuthenticationStatus:
    out: ClusterPeerAuthenticationStatus = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("InUse") is not None:
        out["in_use"] = data["InUse"]
    return out
