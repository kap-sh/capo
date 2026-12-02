"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#ProvenanceLink``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_discovery.types.provenance_relation
    import capo_agent_discovery.types.trust_uri


class ProvenanceLink(TypedDict, closed=True):
    relation: "capo_agent_discovery.types.provenance_relation.ProvenanceRelation"
    """How the contributor got the record."""
    source_id: "capo_agent_discovery.types.trust_uri.trustUri"
    """The source of the record. Not always a URI. On `publishedFrom` it's the value of the record's `identifier` union member, `identifier.uri` or `identifier.domain`, unchanged. On `discoveredFrom` it's the name the registry gave the partner source when it was configured for crawling, not a URL."""


# --- restJson1 ser/de ---
def serialize_json(value: ProvenanceLink) -> dict:
    out: dict = {}
    import capo_agent_discovery.types.provenance_relation

    out["relation"] = capo_agent_discovery.types.provenance_relation.serialize_json(
        value["relation"]
    )
    out["sourceId"] = value["source_id"]
    return out


def deserialize_json(data: dict) -> ProvenanceLink:
    out: ProvenanceLink = {}  # type: ignore[typeddict-item]
    if data.get("relation") is not None:
        import capo_agent_discovery.types.provenance_relation

        out["relation"] = (
            capo_agent_discovery.types.provenance_relation.deserialize_json(
                data["relation"]
            )
        )
    else:
        import typing

        out["relation"] = typing.cast(
            "capo_agent_discovery.types.provenance_relation.ProvenanceRelation", ""
        )
    if data.get("sourceId") is not None:
        out["source_id"] = data["sourceId"]
    else:
        out["source_id"] = ""
    return out
