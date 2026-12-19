"""Generated from Smithy shape ``com.amazonaws.coda#AcceptDelegationRenewalOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.delegation_transition


class AcceptDelegationRenewalOutput(TypedDict, closed=True):
    delegation: "capo_coda.types.delegation_transition.DelegationTransition"
    """<p>The updated delegation.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AcceptDelegationRenewalOutput) -> dict:
    out: dict = {}
    import capo_coda.types.delegation_transition

    out["Delegation"] = capo_coda.types.delegation_transition.serialize_aws_json_1_0(
        value["delegation"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> AcceptDelegationRenewalOutput:
    out: AcceptDelegationRenewalOutput = {}  # type: ignore[typeddict-item]
    if data.get("Delegation") is not None:
        import capo_coda.types.delegation_transition

        out["delegation"] = (
            capo_coda.types.delegation_transition.deserialize_aws_json_1_0(
                data["Delegation"]
            )
        )
    else:
        raise DeserializationError("AcceptDelegationRenewalOutput.delegation required")
    return out
