"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeAccessPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id


class DescribeAccessPolicyRequest(TypedDict, closed=True):
    access_policy_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the access policy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAccessPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAccessPolicyRequest:
    out: DescribeAccessPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("accessPolicyId") is not None:
        out["access_policy_id"] = data["accessPolicyId"]
    else:
        out["access_policy_id"] = ""
    return out
