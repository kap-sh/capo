"""Generated from Smithy shape ``com.amazonaws.securityhub#SoftwareStringFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.software_string_field
    import capo_securityhub.types.string_filter


class SoftwareStringFilter(TypedDict, closed=True):
    field_name: NotRequired[
        "capo_securityhub.types.software_string_field.SoftwareStringField"
    ]
    """<p>The name of the field.</p>"""
    filter: NotRequired["capo_securityhub.types.string_filter.StringFilter"]
    """<p>The string value and comparison operator to filter on. Supported comparisons are <code>EQUALS</code>, <code>NOT_EQUALS</code>, <code>PREFIX</code>, and <code>PREFIX_NOT_EQUALS</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SoftwareStringFilter) -> dict:
    out: dict = {}
    if "field_name" in value:
        import capo_securityhub.types.software_string_field

        out["FieldName"] = capo_securityhub.types.software_string_field._serialize_json(
            value["field_name"]
        )
    if "filter" in value:
        import capo_securityhub.types.string_filter

        out["Filter"] = capo_securityhub.types.string_filter._serialize_json(
            value["filter"]
        )
    return out
