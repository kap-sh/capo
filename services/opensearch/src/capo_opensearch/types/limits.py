"""Generated from Smithy shape ``com.amazonaws.opensearch#Limits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.additional_limit_list
    import capo_opensearch.types.instance_limits
    import capo_opensearch.types.storage_type_list


class Limits(TypedDict, closed=True):
    storage_types: NotRequired[
        "capo_opensearch.types.storage_type_list.StorageTypeList"
    ]
    """<p>Storage-related attributes that are available for a given instance type.</p>"""
    instance_limits: NotRequired["capo_opensearch.types.instance_limits.InstanceLimits"]
    """<p>The limits for a given instance type.</p>"""
    additional_limits: NotRequired[
        "capo_opensearch.types.additional_limit_list.AdditionalLimitList"
    ]
    """<p>List of additional limits that are specific to a given instance type for each of its instance roles.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Limits:
    out: Limits = {}  # type: ignore[typeddict-item]
    if data.get("StorageTypes") is not None:
        import capo_opensearch.types.storage_type_list

        out["storage_types"] = (
            capo_opensearch.types.storage_type_list._deserialize_json(
                data["StorageTypes"]
            )
        )
    if data.get("InstanceLimits") is not None:
        import capo_opensearch.types.instance_limits

        out["instance_limits"] = (
            capo_opensearch.types.instance_limits._deserialize_json(
                data["InstanceLimits"]
            )
        )
    if data.get("AdditionalLimits") is not None:
        import capo_opensearch.types.additional_limit_list

        out["additional_limits"] = (
            capo_opensearch.types.additional_limit_list._deserialize_json(
                data["AdditionalLimits"]
            )
        )
    return out
