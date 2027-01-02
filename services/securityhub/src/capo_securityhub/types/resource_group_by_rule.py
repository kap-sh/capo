"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceGroupByRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.resource_group_by_field
    import capo_securityhub.types.resources_filters


class ResourceGroupByRule(TypedDict, closed=True):
    group_by_field: NotRequired[
        "capo_securityhub.types.resource_group_by_field.ResourceGroupByField"
    ]
    """<p>Specifies the attribute that resources should be grouped by.</p>"""
    filters: NotRequired["capo_securityhub.types.resources_filters.ResourcesFilters"]
    """<p>The criteria used to select resources and associated security findings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceGroupByRule) -> dict:
    out: dict = {}
    if "group_by_field" in value:
        import capo_securityhub.types.resource_group_by_field

        out["GroupByField"] = (
            capo_securityhub.types.resource_group_by_field._serialize_json(
                value["group_by_field"]
            )
        )
    if "filters" in value:
        import capo_securityhub.types.resources_filters

        out["Filters"] = capo_securityhub.types.resources_filters._serialize_json(
            value["filters"]
        )
    return out
