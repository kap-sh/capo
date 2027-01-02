"""Generated from Smithy shape ``com.amazonaws.opensearch#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.non_empty_string
    import capo_opensearch.types.value_string_list


class Filter(TypedDict, closed=True):
    name: NotRequired["capo_opensearch.types.non_empty_string.NonEmptyString"]
    """<p>The name of the filter.</p>"""
    values: NotRequired["capo_opensearch.types.value_string_list.ValueStringList"]
    """<p>One or more values for the filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "values" in value:
        import capo_opensearch.types.value_string_list

        out["Values"] = capo_opensearch.types.value_string_list._serialize_json(
            value["values"]
        )
    return out
