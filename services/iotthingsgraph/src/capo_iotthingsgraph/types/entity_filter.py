"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#EntityFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.entity_filter_name
    import capo_iotthingsgraph.types.entity_filter_values


class EntityFilter(TypedDict, closed=True):
    name: NotRequired["capo_iotthingsgraph.types.entity_filter_name.EntityFilterName"]
    """<p>The name of the entity search filter field. <code>REFERENCED_ENTITY_ID</code> filters on entities that are used by the entity in the result set. For example, you can filter on the ID of a property that is used in a state.</p>"""
    value: NotRequired[
        "capo_iotthingsgraph.types.entity_filter_values.EntityFilterValues"
    ]
    """<p>An array of string values for the search filter field. Multiple values function as AND criteria in the search.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntityFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_iotthingsgraph.types.entity_filter_name

        out["name"] = (
            capo_iotthingsgraph.types.entity_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "value" in value:
        import capo_iotthingsgraph.types.entity_filter_values

        out["value"] = (
            capo_iotthingsgraph.types.entity_filter_values._serialize_aws_json_1_1(
                value["value"]
            )
        )
    return out
