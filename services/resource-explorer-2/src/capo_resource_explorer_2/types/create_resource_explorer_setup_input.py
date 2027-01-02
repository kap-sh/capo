"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#CreateResourceExplorerSetupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.region_list


class CreateResourceExplorerSetupInput(TypedDict, closed=True):
    region_list: "capo_resource_explorer_2.types.region_list.RegionList"
    """<p>A list of Amazon Web Services Regions where Resource Explorer should be configured. Each Region in the list will have a user-owned index created.</p>"""
    aggregator_regions: NotRequired[
        "capo_resource_explorer_2.types.region_list.RegionList"
    ]
    """<p>A list of Amazon Web Services Regions that should be configured as aggregator Regions. Aggregator Regions receive replicated index information from all other Regions where there is a user-owned index.</p>"""
    view_name: "str"
    """<p>The name for the view to be created as part of the Resource Explorer setup. The view name must be unique within the Amazon Web Services account and Region.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateResourceExplorerSetupInput) -> dict:
    out: dict = {}
    import capo_resource_explorer_2.types.region_list

    out["RegionList"] = capo_resource_explorer_2.types.region_list._serialize_json(
        value["region_list"]
    )
    if "aggregator_regions" in value:
        import capo_resource_explorer_2.types.region_list

        out["AggregatorRegions"] = (
            capo_resource_explorer_2.types.region_list._serialize_json(
                value["aggregator_regions"]
            )
        )
    out["ViewName"] = value["view_name"]
    return out
