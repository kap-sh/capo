"""Generated from Smithy shape ``com.amazonaws.dsql#GetClusterPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_id


class GetClusterPolicyInput(TypedDict, closed=True):
    identifier: "capo_dsql.types.cluster_id.ClusterId"
    """<p>The ID of the cluster to retrieve the policy from.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetClusterPolicyInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetClusterPolicyInput:
    out: GetClusterPolicyInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
