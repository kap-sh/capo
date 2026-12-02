"""Generated from Smithy shape ``com.amazonaws.continuum#PolicySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.policy_arn
    import capo_continuum.types.policy_id
    import capo_continuum.types.policy_name
    import capo_continuum.types.supply_chain_policy_type


class PolicySummary(TypedDict, closed=True):
    id: "capo_continuum.types.policy_id.PolicyId"
    """<p>The ID of the policy.</p>"""
    policy_type: "capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType"
    """<p>Identifies this entry as a customer-managed policy.</p>"""
    arn: "capo_continuum.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy.</p>"""
    name: "capo_continuum.types.policy_name.PolicyName"
    """<p>The display name of the policy.</p>"""
    created_at: "datetime.datetime"
    """<p>The time the policy was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time the policy was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicySummary) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_continuum.types.supply_chain_policy_type

    out["policyType"] = capo_continuum.types.supply_chain_policy_type.serialize_json(
        value["policy_type"]
    )
    out["arn"] = value["arn"]
    out["name"] = value["name"]
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    import capo_continuum._protocol.serialize

    out["updatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> PolicySummary:
    out: PolicySummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("policyType") is not None:
        import capo_continuum.types.supply_chain_policy_type

        out["policy_type"] = (
            capo_continuum.types.supply_chain_policy_type.deserialize_json(
                data["policyType"]
            )
        )
    else:
        import typing

        out["policy_type"] = typing.cast(
            "capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType", ""
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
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
