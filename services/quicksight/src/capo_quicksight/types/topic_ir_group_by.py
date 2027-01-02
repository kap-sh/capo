"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicIRGroupBy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.display_format
    import capo_quicksight.types.display_format_options
    import capo_quicksight.types.identifier
    import capo_quicksight.types.named_entity_ref
    import capo_quicksight.types.topic_sort_clause
    import capo_quicksight.types.topic_time_granularity


class TopicIRGroupBy(TypedDict, closed=True):
    field_name: NotRequired["capo_quicksight.types.identifier.Identifier"]
    """<p>The field name for the <code>TopicIRGroupBy</code>.</p>"""
    time_granularity: NotRequired[
        "capo_quicksight.types.topic_time_granularity.TopicTimeGranularity"
    ]
    """<p>The time granularity for the <code>TopicIRGroupBy</code>.</p>"""
    sort: NotRequired["capo_quicksight.types.topic_sort_clause.TopicSortClause"]
    """<p>The sort for the <code>TopicIRGroupBy</code>.</p>"""
    display_format: NotRequired["capo_quicksight.types.display_format.DisplayFormat"]
    """<p>The display format for the <code>TopicIRGroupBy</code>.</p>"""
    display_format_options: NotRequired[
        "capo_quicksight.types.display_format_options.DisplayFormatOptions"
    ]
    named_entity: NotRequired["capo_quicksight.types.named_entity_ref.NamedEntityRef"]
    """<p>The named entity for the <code>TopicIRGroupBy</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TopicIRGroupBy) -> dict:
    out: dict = {}
    if "field_name" in value:
        import capo_quicksight.types.identifier

        out["FieldName"] = capo_quicksight.types.identifier._serialize_json(
            value["field_name"]
        )
    if "time_granularity" in value:
        import capo_quicksight.types.topic_time_granularity

        out["TimeGranularity"] = (
            capo_quicksight.types.topic_time_granularity._serialize_json(
                value["time_granularity"]
            )
        )
    if "sort" in value:
        import capo_quicksight.types.topic_sort_clause

        out["Sort"] = capo_quicksight.types.topic_sort_clause._serialize_json(
            value["sort"]
        )
    if "display_format" in value:
        import capo_quicksight.types.display_format

        out["DisplayFormat"] = capo_quicksight.types.display_format._serialize_json(
            value["display_format"]
        )
    if "display_format_options" in value:
        import capo_quicksight.types.display_format_options

        out["DisplayFormatOptions"] = (
            capo_quicksight.types.display_format_options._serialize_json(
                value["display_format_options"]
            )
        )
    if "named_entity" in value:
        import capo_quicksight.types.named_entity_ref

        out["NamedEntity"] = capo_quicksight.types.named_entity_ref._serialize_json(
            value["named_entity"]
        )
    return out


def _deserialize_json(data: dict) -> TopicIRGroupBy:
    out: TopicIRGroupBy = {}  # type: ignore[typeddict-item]
    if data.get("FieldName") is not None:
        import capo_quicksight.types.identifier

        out["field_name"] = capo_quicksight.types.identifier._deserialize_json(
            data["FieldName"]
        )
    if data.get("TimeGranularity") is not None:
        import capo_quicksight.types.topic_time_granularity

        out["time_granularity"] = (
            capo_quicksight.types.topic_time_granularity._deserialize_json(
                data["TimeGranularity"]
            )
        )
    if data.get("Sort") is not None:
        import capo_quicksight.types.topic_sort_clause

        out["sort"] = capo_quicksight.types.topic_sort_clause._deserialize_json(
            data["Sort"]
        )
    if data.get("DisplayFormat") is not None:
        import capo_quicksight.types.display_format

        out["display_format"] = capo_quicksight.types.display_format._deserialize_json(
            data["DisplayFormat"]
        )
    if data.get("DisplayFormatOptions") is not None:
        import capo_quicksight.types.display_format_options

        out["display_format_options"] = (
            capo_quicksight.types.display_format_options._deserialize_json(
                data["DisplayFormatOptions"]
            )
        )
    if data.get("NamedEntity") is not None:
        import capo_quicksight.types.named_entity_ref

        out["named_entity"] = capo_quicksight.types.named_entity_ref._deserialize_json(
            data["NamedEntity"]
        )
    return out
