"""Generated from Smithy shape ``com.amazonaws.datazone#EntityPattern``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.filter_clause
    import capo_datazone.types.graph_entity_type


class EntityPattern(TypedDict, closed=True):
    entity_type: "capo_datazone.types.graph_entity_type.GraphEntityType"
    """<p>The type of entity to be matched during the graph query.</p>"""
    identifier: "str"
    """<p>The identifier of the root entity to start traversal from during the graph query.</p>"""
    filters: NotRequired["capo_datazone.types.filter_clause.FilterClause"]


# --- restJson1 ser/de ---
def _serialize_json(value: EntityPattern) -> dict:
    out: dict = {}
    import capo_datazone.types.graph_entity_type

    out["entityType"] = capo_datazone.types.graph_entity_type._serialize_json(
        value["entity_type"]
    )
    out["identifier"] = value["identifier"]
    if "filters" in value:
        import capo_datazone.types.filter_clause

        out["filters"] = capo_datazone.types.filter_clause._serialize_json(
            value["filters"]
        )
    return out
