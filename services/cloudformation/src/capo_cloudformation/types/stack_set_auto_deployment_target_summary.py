"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetAutoDeploymentTargetSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.organizational_unit_id
    import capo_cloudformation.types.region_list


class StackSetAutoDeploymentTargetSummary(TypedDict, closed=True):
    organizational_unit_id: NotRequired[
        "capo_cloudformation.types.organizational_unit_id.OrganizationalUnitId"
    ]
    """<p>The organization root ID or organizational unit (OU) IDs where the StackSet is targeted.</p>"""
    regions: NotRequired["capo_cloudformation.types.region_list.RegionList"]
    """<p>The list of Regions targeted for this organization or OU.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackSetAutoDeploymentTargetSummary:
    out: StackSetAutoDeploymentTargetSummary = {}  # type: ignore[typeddict-item]
    child_organizational_unit_id = el.find("OrganizationalUnitId")
    if child_organizational_unit_id is not None:
        out["organizational_unit_id"] = str(child_organizational_unit_id.text or "")
    child_regions = el.find("Regions")
    if child_regions is not None:
        import capo_cloudformation.types.region_list

        out["regions"] = capo_cloudformation.types.region_list._deserialize_query(
            child_regions
        )
    return out
