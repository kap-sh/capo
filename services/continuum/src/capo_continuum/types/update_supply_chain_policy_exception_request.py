"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateSupplyChainPolicyExceptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import capo_continuum.types.policy_exception_id
    import capo_continuum.types.supply_chain_policy_exception


class UpdateSupplyChainPolicyExceptionRequest(TypedDict, closed=True):
    id: "capo_continuum.types.policy_exception_id.PolicyExceptionId"
    """<p>The ID of the policy exception to update.</p>"""
    exception: (
        "capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException"
    )
    """<p>The updated policy exception. The name and policyArn must match the existing exception.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSupplyChainPolicyExceptionRequest) -> dict:
    out: dict = {}
    import capo_continuum.types.supply_chain_policy_exception

    out["exception"] = (
        capo_continuum.types.supply_chain_policy_exception.serialize_json(
            value["exception"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateSupplyChainPolicyExceptionRequest:
    out: UpdateSupplyChainPolicyExceptionRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("exception") is not None:
        import capo_continuum.types.supply_chain_policy_exception

        out["exception"] = (
            capo_continuum.types.supply_chain_policy_exception.deserialize_json(
                data["exception"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateSupplyChainPolicyExceptionRequest.exception required"
        )
    return out
