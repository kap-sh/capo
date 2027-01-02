"""Generated from Smithy shape ``com.amazonaws.connectcases#CustomFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.custom_fields_filter


class CustomFilter(TypedDict, closed=True):
    fields: NotRequired[
        "capo_connectcases.types.custom_fields_filter.CustomFieldsFilter"
    ]
    """<p>Filter conditions for custom fields.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomFilter) -> dict:
    out: dict = {}
    if "fields" in value:
        import capo_connectcases.types.custom_fields_filter

        out["fields"] = capo_connectcases.types.custom_fields_filter._serialize_json(
            value["fields"]
        )
    return out
