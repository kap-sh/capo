"""Generated from Smithy shape ``com.amazonaws.connect#SearchableSegmentAttributesCriteria``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.searchable_segment_attribute_key
    import capo_connect.types.searchable_segment_attribute_value_list


class SearchableSegmentAttributesCriteria(TypedDict, closed=True):
    key: "capo_connect.types.searchable_segment_attribute_key.SearchableSegmentAttributeKey"
    """<p>The key containing a searchable segment attribute.</p>"""
    values: "capo_connect.types.searchable_segment_attribute_value_list.SearchableSegmentAttributeValueList"
    """<p>The list of values to search for within a searchable segment attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchableSegmentAttributesCriteria) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_connect.types.searchable_segment_attribute_value_list

    out["Values"] = (
        capo_connect.types.searchable_segment_attribute_value_list._serialize_json(
            value["values"]
        )
    )
    return out


def _redact_sensitive(value: SearchableSegmentAttributesCriteria) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "key" in value:
        out["key"] = "*** Sensitive Data Redacted ***"
    if "values" in value:
        out["values"] = "*** Sensitive Data Redacted ***"
    return out
