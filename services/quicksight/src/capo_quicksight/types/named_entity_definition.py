"""Generated from Smithy shape ``com.amazonaws.quicksight#NamedEntityDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.limited_string
    import capo_quicksight.types.named_entity_definition_metric
    import capo_quicksight.types.nullable_boolean
    import capo_quicksight.types.nullable_integer
    import capo_quicksight.types.property_role
    import capo_quicksight.types.property_usage


class NamedEntityDefinition(TypedDict, closed=True):
    field_name: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The name of the entity.</p>"""
    property_name: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The property name to be used for the named entity.</p>"""
    property_role: NotRequired["capo_quicksight.types.property_role.PropertyRole"]
    """<p>The property role. Valid values for this structure are <code>PRIMARY</code> and <code>ID</code>.</p>"""
    property_usage: NotRequired["capo_quicksight.types.property_usage.PropertyUsage"]
    """<p>The property usage. Valid values for this structure are <code>INHERIT</code>, <code>DIMENSION</code>, and <code>MEASURE</code>.</p>"""
    metric: NotRequired[
        "capo_quicksight.types.named_entity_definition_metric.NamedEntityDefinitionMetric"
    ]
    """<p>The definition of a metric.</p>"""
    rank_order: NotRequired["capo_quicksight.types.nullable_integer.NullableInteger"]
    """<p>The rank order of the named entity definition.</p>"""
    presentation_order: NotRequired[
        "capo_quicksight.types.nullable_integer.NullableInteger"
    ]
    """<p>The presentation order of the named entity definition.</p>"""
    is_hidden: NotRequired["capo_quicksight.types.nullable_boolean.NullableBoolean"]
    """<p>A Boolean value that indicates whether the named entity definition is hidden.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NamedEntityDefinition) -> dict:
    out: dict = {}
    if "field_name" in value:
        out["FieldName"] = value["field_name"]
    if "property_name" in value:
        out["PropertyName"] = value["property_name"]
    if "property_role" in value:
        import capo_quicksight.types.property_role

        out["PropertyRole"] = capo_quicksight.types.property_role._serialize_json(
            value["property_role"]
        )
    if "property_usage" in value:
        import capo_quicksight.types.property_usage

        out["PropertyUsage"] = capo_quicksight.types.property_usage._serialize_json(
            value["property_usage"]
        )
    if "metric" in value:
        import capo_quicksight.types.named_entity_definition_metric

        out["Metric"] = (
            capo_quicksight.types.named_entity_definition_metric._serialize_json(
                value["metric"]
            )
        )
    if "rank_order" in value:
        out["RankOrder"] = value["rank_order"]
    if "presentation_order" in value:
        out["PresentationOrder"] = value["presentation_order"]
    if "is_hidden" in value:
        out["IsHidden"] = value["is_hidden"]
    return out


def _deserialize_json(data: dict) -> NamedEntityDefinition:
    out: NamedEntityDefinition = {}  # type: ignore[typeddict-item]
    if data.get("FieldName") is not None:
        out["field_name"] = data["FieldName"]
    if data.get("PropertyName") is not None:
        out["property_name"] = data["PropertyName"]
    if data.get("PropertyRole") is not None:
        import capo_quicksight.types.property_role

        out["property_role"] = capo_quicksight.types.property_role._deserialize_json(
            data["PropertyRole"]
        )
    if data.get("PropertyUsage") is not None:
        import capo_quicksight.types.property_usage

        out["property_usage"] = capo_quicksight.types.property_usage._deserialize_json(
            data["PropertyUsage"]
        )
    if data.get("Metric") is not None:
        import capo_quicksight.types.named_entity_definition_metric

        out["metric"] = (
            capo_quicksight.types.named_entity_definition_metric._deserialize_json(
                data["Metric"]
            )
        )
    if data.get("RankOrder") is not None:
        out["rank_order"] = data["RankOrder"]
    if data.get("PresentationOrder") is not None:
        out["presentation_order"] = data["PresentationOrder"]
    if data.get("IsHidden") is not None:
        out["is_hidden"] = data["IsHidden"]
    return out
