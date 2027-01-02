"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#Limits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.additional_limit_list
    import capo_elasticsearch_service.types.instance_limits
    import capo_elasticsearch_service.types.storage_type_list


class Limits(TypedDict, closed=True):
    storage_types: NotRequired[
        "capo_elasticsearch_service.types.storage_type_list.StorageTypeList"
    ]
    """<p>StorageType represents the list of storage related types and attributes that are available for given InstanceType. </p>"""
    instance_limits: NotRequired[
        "capo_elasticsearch_service.types.instance_limits.InstanceLimits"
    ]
    additional_limits: NotRequired[
        "capo_elasticsearch_service.types.additional_limit_list.AdditionalLimitList"
    ]
    """<p> List of additional limits that are specific to a given InstanceType and for each of it's <code> <a>InstanceRole</a> </code> . </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Limits:
    out: Limits = {}  # type: ignore[typeddict-item]
    if data.get("StorageTypes") is not None:
        import capo_elasticsearch_service.types.storage_type_list

        out["storage_types"] = (
            capo_elasticsearch_service.types.storage_type_list._deserialize_json(
                data["StorageTypes"]
            )
        )
    if data.get("InstanceLimits") is not None:
        import capo_elasticsearch_service.types.instance_limits

        out["instance_limits"] = (
            capo_elasticsearch_service.types.instance_limits._deserialize_json(
                data["InstanceLimits"]
            )
        )
    if data.get("AdditionalLimits") is not None:
        import capo_elasticsearch_service.types.additional_limit_list

        out["additional_limits"] = (
            capo_elasticsearch_service.types.additional_limit_list._deserialize_json(
                data["AdditionalLimits"]
            )
        )
    return out
