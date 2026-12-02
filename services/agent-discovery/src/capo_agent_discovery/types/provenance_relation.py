"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#ProvenanceRelation``."""

from typing import Literal, TypeAlias, cast

"""A provenance link's `relation`, in AI Catalog's verb-phrase style (AI Catalog leaves it free text), and the value of an ARD entry's `com.amazon.route53.registry.origin` extension. The `provenance` filter on SearchPublicRecords and ARD takes these values or `authoritative`, `discovered` and `federated`, in any case."""
ProvenanceRelation: TypeAlias = Literal[
    "publishedFrom",
    "discoveredFrom",
    "federatedFrom",
]


# --- restJson1 ser/de ---
def serialize_json(value: ProvenanceRelation) -> str:
    return value


def deserialize_json(data: str) -> ProvenanceRelation:
    return cast(ProvenanceRelation, data)
