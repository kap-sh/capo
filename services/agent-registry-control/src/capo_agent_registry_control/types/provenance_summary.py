"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ProvenanceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.provenance_relation
    import capo_agent_registry_control.types.source_id
    import capo_agent_registry_control.types.source_type


class ProvenanceSummary(TypedDict, closed=True):
    relation: "capo_agent_registry_control.types.provenance_relation.ProvenanceRelation"
    """<p>The relationship between the registry record and its upstream source. <code>DETECTED_FROM</code> indicates that the record was auto-detected from the source resource.</p>"""
    source_id: "capo_agent_registry_control.types.source_id.SourceId"
    """<p>The identifier of the upstream source that the registry record was detected from.</p>"""
    source_type: NotRequired["capo_agent_registry_control.types.source_type.SourceType"]
    """<p>The type of the upstream source that the registry record was detected from.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProvenanceSummary:
    out: ProvenanceSummary = {}  # type: ignore[typeddict-item]
    if data.get("relation") is not None:
        import capo_agent_registry_control.types.provenance_relation

        out["relation"] = (
            capo_agent_registry_control.types.provenance_relation._deserialize_json(
                data["relation"]
            )
        )
    else:
        import typing

        out["relation"] = typing.cast(
            "capo_agent_registry_control.types.provenance_relation.ProvenanceRelation",
            "",
        )
    if data.get("sourceId") is not None:
        out["source_id"] = data["sourceId"]
    else:
        out["source_id"] = ""
    if data.get("sourceType") is not None:
        import capo_agent_registry_control.types.source_type

        out["source_type"] = (
            capo_agent_registry_control.types.source_type._deserialize_json(
                data["sourceType"]
            )
        )
    return out
