"""Generated from Smithy shape ``com.amazonaws.context#TriggeringPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.triggering_policy_id_string


class TriggeringPolicy(TypedDict, closed=True):
    policy_id: "capo_context.types.triggering_policy_id_string.TriggeringPolicyIdString"
    """<p>The ID of the curation policy that routed the change set to review.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TriggeringPolicy) -> dict:
    out: dict = {}
    out["policyId"] = value["policy_id"]
    return out


def deserialize_cbor(data: dict) -> TriggeringPolicy:
    out: TriggeringPolicy = {}  # type: ignore[typeddict-item]
    if data.get("policyId") is not None:
        out["policy_id"] = data["policyId"]
    else:
        out["policy_id"] = ""
    return out
