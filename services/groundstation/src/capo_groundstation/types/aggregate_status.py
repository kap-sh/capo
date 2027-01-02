"""Generated from Smithy shape ``com.amazonaws.groundstation#AggregateStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.agent_status
    import capo_groundstation.types.signature_map


class AggregateStatus(TypedDict, closed=True):
    status: "capo_groundstation.types.agent_status.AgentStatus"
    """<p>Aggregate status.</p>"""
    signature_map: NotRequired["capo_groundstation.types.signature_map.SignatureMap"]
    """<p>Sparse map of failure signatures.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AggregateStatus) -> dict:
    out: dict = {}
    import capo_groundstation.types.agent_status

    out["status"] = capo_groundstation.types.agent_status._serialize_json(
        value["status"]
    )
    if "signature_map" in value:
        import capo_groundstation.types.signature_map

        out["signatureMap"] = capo_groundstation.types.signature_map._serialize_json(
            value["signature_map"]
        )
    return out
