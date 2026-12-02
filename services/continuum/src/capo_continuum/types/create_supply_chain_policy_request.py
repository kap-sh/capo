"""Generated from Smithy shape ``com.amazonaws.continuum#CreateSupplyChainPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import capo_continuum.types.client_token
    import capo_continuum.types.supply_chain_policy
    import capo_continuum.types.tag_map


class CreateSupplyChainPolicyRequest(TypedDict, closed=True):
    policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy"
    """<p>The policy to create: its name, description, and rules.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>Tags to add to the policy when it's created.</p>"""
    client_token: NotRequired["capo_continuum.types.client_token.ClientToken"]
    """<p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same policy returns the policy it created. The same token with a different policy, or after that policy was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the policy's tags unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSupplyChainPolicyRequest) -> dict:
    out: dict = {}
    import capo_continuum.types.supply_chain_policy

    out["policy"] = capo_continuum.types.supply_chain_policy.serialize_json(
        value["policy"]
    )
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.serialize_json(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateSupplyChainPolicyRequest:
    out: CreateSupplyChainPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        import capo_continuum.types.supply_chain_policy

        out["policy"] = capo_continuum.types.supply_chain_policy.deserialize_json(
            data["policy"]
        )
    else:
        raise DeserializationError("CreateSupplyChainPolicyRequest.policy required")
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.deserialize_json(data["tags"])
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
