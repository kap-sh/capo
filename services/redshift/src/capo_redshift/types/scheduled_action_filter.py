"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledActionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.scheduled_action_filter_name
    import capo_redshift.types.value_string_list


class ScheduledActionFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_redshift.types.scheduled_action_filter_name.ScheduledActionFilterName"
    ]
    """<p>The type of element to filter. </p>"""
    values: NotRequired["capo_redshift.types.value_string_list.ValueStringList"]
    """<p>List of values. Compare if the value (of type defined by <code>Name</code>) equals an item in the list of scheduled actions. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ScheduledActionFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        import capo_redshift.types.scheduled_action_filter_name

        capo_redshift.types.scheduled_action_filter_name._serialize_query(
            value["name"], pairs, f"{key_prefix}Name"
        )
    if "values" in value:
        import capo_redshift.types.value_string_list

        capo_redshift.types.value_string_list._serialize_query(
            value["values"], pairs, f"{key_prefix}Values"
        )
