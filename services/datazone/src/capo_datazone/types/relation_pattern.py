"""Generated from Smithy shape ``com.amazonaws.datazone#RelationPattern``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.relation_direction
    import capo_datazone.types.relation_type


class RelationPattern(TypedDict, closed=True):
    relation_type: "capo_datazone.types.relation_type.RelationType"
    """<p>The type of relation to query.</p>"""
    relation_direction: "capo_datazone.types.relation_direction.RelationDirection"
    """<p>The direction to query.</p>"""
    max_path_length: NotRequired["int"]
    """<p>The number of hops to query.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RelationPattern) -> dict:
    out: dict = {}
    import capo_datazone.types.relation_type

    out["relationType"] = capo_datazone.types.relation_type._serialize_json(
        value["relation_type"]
    )
    import capo_datazone.types.relation_direction

    out["relationDirection"] = capo_datazone.types.relation_direction._serialize_json(
        value["relation_direction"]
    )
    if "max_path_length" in value:
        out["maxPathLength"] = value["max_path_length"]
    return out
