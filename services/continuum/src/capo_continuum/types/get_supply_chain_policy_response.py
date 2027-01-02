"""Generated from Smithy shape ``com.amazonaws.continuum#GetSupplyChainPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.policy_arn
    import capo_continuum.types.policy_id
    import capo_continuum.types.supply_chain_policy
    import capo_continuum.types.tag_map


class GetSupplyChainPolicyResponse(TypedDict, closed=True):
    id: "capo_continuum.types.policy_id.PolicyId"
    """<p>The ID of the policy.</p>"""
    arn: "capo_continuum.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy.</p>"""
    policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy"
    """<p>The name, description, and rules of the policy.</p>"""
    created_at: "datetime.datetime"
    """<p>The time the policy was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time the policy was last updated.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>The tags on the policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSupplyChainPolicyResponse:
    out: GetSupplyChainPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("policy") is not None:
        import capo_continuum.types.supply_chain_policy

        out["policy"] = capo_continuum.types.supply_chain_policy._deserialize_json(
            data["policy"]
        )
    else:
        raise DeserializationError("GetSupplyChainPolicyResponse.policy required")
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map._deserialize_json(data["tags"])
    return out
