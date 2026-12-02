"""Generated from Smithy shape ``com.amazonaws.continuum#CreateSupplyChainPolicyExceptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import capo_continuum.types.client_token
    import capo_continuum.types.supply_chain_policy_exception
    import capo_continuum.types.tag_map


class CreateSupplyChainPolicyExceptionRequest(TypedDict, closed=True):
    exception: (
        "capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException"
    )
    """<p>The exception to create: the policy and rules it suppresses, the package it applies to, a justification, and an expiry time.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>Tags to add to the policy exception when it's created.</p>"""
    client_token: NotRequired["capo_continuum.types.client_token.ClientToken"]
    """<p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same exception returns the exception it created. The same token with a different exception, or after that exception was deleted, returns ConflictException. Tags are not compared, and a repeated create leaves the exception's tags unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSupplyChainPolicyExceptionRequest) -> dict:
    out: dict = {}
    import capo_continuum.types.supply_chain_policy_exception

    out["exception"] = (
        capo_continuum.types.supply_chain_policy_exception.serialize_json(
            value["exception"]
        )
    )
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.serialize_json(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateSupplyChainPolicyExceptionRequest:
    out: CreateSupplyChainPolicyExceptionRequest = {}  # type: ignore[typeddict-item]
    if data.get("exception") is not None:
        import capo_continuum.types.supply_chain_policy_exception

        out["exception"] = (
            capo_continuum.types.supply_chain_policy_exception.deserialize_json(
                data["exception"]
            )
        )
    else:
        raise DeserializationError(
            "CreateSupplyChainPolicyExceptionRequest.exception required"
        )
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.deserialize_json(data["tags"])
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
