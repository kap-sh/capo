"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#TrustManifest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_discovery.types.provenance_link_list
    import capo_agent_discovery.types.trust_uri


class TrustManifest(TypedDict, closed=True):
    contributor: "capo_agent_discovery.types.trust_uri.trustUri"
    """Absolute URI of the contributor these claims are attributed to."""
    provenance: NotRequired[
        "capo_agent_discovery.types.provenance_link_list.ProvenanceLinkList"
    ]
    """The record's lineage as the contributor states it: how the contributor got the record, and from which source."""


# --- restJson1 ser/de ---
def serialize_json(value: TrustManifest) -> dict:
    out: dict = {}
    out["contributor"] = value["contributor"]
    if "provenance" in value:
        import capo_agent_discovery.types.provenance_link_list

        out["provenance"] = (
            capo_agent_discovery.types.provenance_link_list.serialize_json(
                value["provenance"]
            )
        )
    return out


def deserialize_json(data: dict) -> TrustManifest:
    out: TrustManifest = {}  # type: ignore[typeddict-item]
    if data.get("contributor") is not None:
        out["contributor"] = data["contributor"]
    else:
        out["contributor"] = ""
    if data.get("provenance") is not None:
        import capo_agent_discovery.types.provenance_link_list

        out["provenance"] = (
            capo_agent_discovery.types.provenance_link_list.deserialize_json(
                data["provenance"]
            )
        )
    return out
