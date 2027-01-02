"""Generated from Smithy shape ``com.amazonaws.glue#SearchMapFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.search_attribute
    import capo_glue.types.search_map_filter_value
    import capo_glue.types.search_map_key


class SearchMapFilter(TypedDict, closed=True):
    attribute: "capo_glue.types.search_attribute.SearchAttribute"
    """<p>The map attribute name to filter on.</p>"""
    key: "capo_glue.types.search_map_key.SearchMapKey"
    """<p>The key within the map attribute to filter on.</p>"""
    value: "capo_glue.types.search_map_filter_value.SearchMapFilterValue"
    """<p>The value to compare against.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchMapFilter) -> dict:
    out: dict = {}
    out["Attribute"] = value["attribute"]
    out["Key"] = value["key"]
    import capo_glue.types.search_map_filter_value

    out["Value"] = capo_glue.types.search_map_filter_value._serialize_aws_json_1_1(
        value["value"]
    )
    return out
