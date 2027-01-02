"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#InstanceCountLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.maximum_instance_count
    import capo_elasticsearch_service.types.minimum_instance_count


class InstanceCountLimits(TypedDict, closed=True):
    minimum_instance_count: (
        "capo_elasticsearch_service.types.minimum_instance_count.MinimumInstanceCount"
    )
    maximum_instance_count: (
        "capo_elasticsearch_service.types.maximum_instance_count.MaximumInstanceCount"
    )


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceCountLimits:
    out: InstanceCountLimits = {}  # type: ignore[typeddict-item]
    if data.get("MinimumInstanceCount") is not None:
        out["minimum_instance_count"] = data["MinimumInstanceCount"]
    else:
        out["minimum_instance_count"] = 0
    if data.get("MaximumInstanceCount") is not None:
        out["maximum_instance_count"] = data["MaximumInstanceCount"]
    else:
        out["maximum_instance_count"] = 0
    return out
