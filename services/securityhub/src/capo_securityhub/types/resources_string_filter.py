"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesStringFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.resources_string_field
    import capo_securityhub.types.string_filter


class ResourcesStringFilter(TypedDict, closed=True):
    field_name: NotRequired[
        "capo_securityhub.types.resources_string_field.ResourcesStringField"
    ]
    """<p>The name of the field.</p>"""
    filter: NotRequired["capo_securityhub.types.string_filter.StringFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcesStringFilter) -> dict:
    out: dict = {}
    if "field_name" in value:
        import capo_securityhub.types.resources_string_field

        out["FieldName"] = (
            capo_securityhub.types.resources_string_field._serialize_json(
                value["field_name"]
            )
        )
    if "filter" in value:
        import capo_securityhub.types.string_filter

        out["Filter"] = capo_securityhub.types.string_filter._serialize_json(
            value["filter"]
        )
    return out


def _deserialize_json(data: dict) -> ResourcesStringFilter:
    out: ResourcesStringFilter = {}  # type: ignore[typeddict-item]
    if data.get("FieldName") is not None:
        import capo_securityhub.types.resources_string_field

        out["field_name"] = (
            capo_securityhub.types.resources_string_field._deserialize_json(
                data["FieldName"]
            )
        )
    if data.get("Filter") is not None:
        import capo_securityhub.types.string_filter

        out["filter"] = capo_securityhub.types.string_filter._deserialize_json(
            data["Filter"]
        )
    return out
