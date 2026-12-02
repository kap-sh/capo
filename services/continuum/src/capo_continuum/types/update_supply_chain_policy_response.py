"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateSupplyChainPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.policy_arn
    import capo_continuum.types.policy_id
    import capo_continuum.types.supply_chain_policy


class UpdateSupplyChainPolicyResponse(TypedDict, closed=True):
    id: "capo_continuum.types.policy_id.PolicyId"
    """<p>The ID of the policy.</p>"""
    arn: "capo_continuum.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy.</p>"""
    policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy"
    """<p>The policy as stored after the update.</p>"""
    created_at: "datetime.datetime"
    """<p>The time the policy was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time of this update.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSupplyChainPolicyResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    import capo_continuum.types.supply_chain_policy

    out["policy"] = capo_continuum.types.supply_chain_policy.serialize_json(
        value["policy"]
    )
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    import capo_continuum._protocol.serialize

    out["updatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> UpdateSupplyChainPolicyResponse:
    out: UpdateSupplyChainPolicyResponse = {}  # type: ignore[typeddict-item]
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

        out["policy"] = capo_continuum.types.supply_chain_policy.deserialize_json(
            data["policy"]
        )
    else:
        raise DeserializationError("UpdateSupplyChainPolicyResponse.policy required")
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
    return out
