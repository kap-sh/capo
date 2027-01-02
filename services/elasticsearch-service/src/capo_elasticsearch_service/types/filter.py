"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.non_empty_string
    import capo_elasticsearch_service.types.value_string_list


class Filter(TypedDict, closed=True):
    name: NotRequired[
        "capo_elasticsearch_service.types.non_empty_string.NonEmptyString"
    ]
    """<p> Specifies the name of the filter. </p>"""
    values: NotRequired[
        "capo_elasticsearch_service.types.value_string_list.ValueStringList"
    ]
    """<p> Contains one or more values for the filter. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "values" in value:
        import capo_elasticsearch_service.types.value_string_list

        out["Values"] = (
            capo_elasticsearch_service.types.value_string_list._serialize_json(
                value["values"]
            )
        )
    return out
