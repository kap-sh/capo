"""Generated from Smithy shape ``com.amazonaws.ec2#GetInstanceTypesFromInstanceRequirementsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_type_info_from_instance_requirements_set
    import capo_ec2.types.string


class GetInstanceTypesFromInstanceRequirementsResult(TypedDict, closed=True):
    instance_types: NotRequired[
        "capo_ec2.types.instance_type_info_from_instance_requirements_set.InstanceTypeInfoFromInstanceRequirementsSet"
    ]
    """<p>The instance types with the specified instance attributes.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> GetInstanceTypesFromInstanceRequirementsResult:
    out: GetInstanceTypesFromInstanceRequirementsResult = {}  # type: ignore[typeddict-item]
    child_instance_types = el.find("instanceTypeSet")
    if child_instance_types is not None:
        import capo_ec2.types.instance_type_info_from_instance_requirements_set

        out["instance_types"] = (
            capo_ec2.types.instance_type_info_from_instance_requirements_set._deserialize_ec2_query(
                child_instance_types
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
