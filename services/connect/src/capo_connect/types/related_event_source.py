"""Generated from Smithy shape ``com.amazonaws.connect#RelatedEventSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.component_alias
    import capo_connect.types.related_event_source_condition_list
    import capo_connect.types.relationship_cardinality
    import capo_connect.types.relationship_cardinality_reduction
    import capo_connect.types.relationship_name


class RelatedEventSource(TypedDict, closed=True):
    alias: "capo_connect.types.component_alias.ComponentAlias"
    """<p>The identifier for this related event source. This value qualifies the attributes contributed by the source, so it must be unique within the metric definition and distinct from the attribute names of the primary event source. Later related event sources can refer to this source by setting their <code>ParentAlias</code> to this value.</p>"""
    parent_alias: NotRequired["capo_connect.types.component_alias.ComponentAlias"]
    """<p>The <code>Alias</code> of an earlier related event source to join from. If omitted, the source is joined onto the metric's primary event source.</p>"""
    relationship: "capo_connect.types.relationship_name.RelationshipName"
    """<p>The relationship that joins this related event source. For example, <code>FLOW_EVENT.CONTACT</code> joins a flow event to its contact. Valid values: <code>CONTACT.EVALUATIONS</code>, <code>CONTACT.FLOW_EVENTS</code>, <code>EVALUATION.CONTACT</code>, and <code>FLOW_EVENT.CONTACT</code>. The relationship starts from the primary event source, or from the parent related event source if you provide <code>ParentAlias</code>. Several related event sources can use the same relationship, and each one is joined separately under its own <code>Alias</code>.</p>"""
    relationship_cardinality: NotRequired[
        "capo_connect.types.relationship_cardinality.RelationshipCardinality"
    ]
    """<p>The cardinality of the relationship, derived from <code>Relationship</code>. Amazon Connect returns this value in responses and ignores it if you provide it in a request. Valid values: <code>TO_ONE</code> | <code>TO_MANY</code>.</p>"""
    conditions: NotRequired[
        "capo_connect.types.related_event_source_condition_list.RelatedEventSourceConditionList"
    ]
    """<p>The conditions on the related event source's attributes that determine which related rows belong to each row of the primary event source.</p>"""
    relationship_cardinality_reduction: NotRequired[
        "capo_connect.types.relationship_cardinality_reduction.RelationshipCardinalityReduction"
    ]
    """<p>How the metric reduces the related rows to a single value for each row of the primary event source. You can't provide this field for a <code>TO_ONE</code> relationship. It is optional for a <code>TO_MANY</code> relationship. If you don't provide it, the metric can read only <code><Alias>.$COUNT</code> and <code><Alias>.$EXISTS</code> from the related event source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedEventSource) -> dict:
    out: dict = {}
    out["Alias"] = value["alias"]
    if "parent_alias" in value:
        out["ParentAlias"] = value["parent_alias"]
    out["Relationship"] = value["relationship"]
    if "relationship_cardinality" in value:
        import capo_connect.types.relationship_cardinality

        out["RelationshipCardinality"] = (
            capo_connect.types.relationship_cardinality._serialize_json(
                value["relationship_cardinality"]
            )
        )
    if "conditions" in value:
        import capo_connect.types.related_event_source_condition_list

        out["Conditions"] = (
            capo_connect.types.related_event_source_condition_list._serialize_json(
                value["conditions"]
            )
        )
    if "relationship_cardinality_reduction" in value:
        import capo_connect.types.relationship_cardinality_reduction

        out["RelationshipCardinalityReduction"] = (
            capo_connect.types.relationship_cardinality_reduction._serialize_json(
                value["relationship_cardinality_reduction"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RelatedEventSource:
    out: RelatedEventSource = {}  # type: ignore[typeddict-item]
    if data.get("Alias") is not None:
        out["alias"] = data["Alias"]
    else:
        out["alias"] = ""
    if data.get("ParentAlias") is not None:
        out["parent_alias"] = data["ParentAlias"]
    if data.get("Relationship") is not None:
        out["relationship"] = data["Relationship"]
    else:
        out["relationship"] = ""
    if data.get("RelationshipCardinality") is not None:
        import capo_connect.types.relationship_cardinality

        out["relationship_cardinality"] = (
            capo_connect.types.relationship_cardinality._deserialize_json(
                data["RelationshipCardinality"]
            )
        )
    if data.get("Conditions") is not None:
        import capo_connect.types.related_event_source_condition_list

        out["conditions"] = (
            capo_connect.types.related_event_source_condition_list._deserialize_json(
                data["Conditions"]
            )
        )
    if data.get("RelationshipCardinalityReduction") is not None:
        import capo_connect.types.relationship_cardinality_reduction

        out["relationship_cardinality_reduction"] = (
            capo_connect.types.relationship_cardinality_reduction._deserialize_json(
                data["RelationshipCardinalityReduction"]
            )
        )
    return out
