"""Generated from Smithy shape ``com.amazonaws.fis#ResolvedTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.target_information_map
    import capo_fis.types.target_name
    import capo_fis.types.target_resource_type_id


class ResolvedTarget(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_fis.types.target_resource_type_id.TargetResourceTypeId"
    ]
    """<p>The resource type of the target.</p>"""
    target_name: NotRequired["capo_fis.types.target_name.TargetName"]
    """<p>The name of the target.</p>"""
    target_information: NotRequired[
        "capo_fis.types.target_information_map.TargetInformationMap"
    ]
    """<p>Information about the target.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResolvedTarget:
    out: ResolvedTarget = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("targetName") is not None:
        out["target_name"] = data["targetName"]
    if data.get("targetInformation") is not None:
        import capo_fis.types.target_information_map

        out["target_information"] = (
            capo_fis.types.target_information_map._deserialize_json(
                data["targetInformation"]
            )
        )
    return out
