"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#InstanceLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.instance_count_limits


class InstanceLimits(TypedDict, closed=True):
    instance_count_limits: NotRequired[
        "capo_elasticsearch_service.types.instance_count_limits.InstanceCountLimits"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceLimits:
    out: InstanceLimits = {}  # type: ignore[typeddict-item]
    if data.get("InstanceCountLimits") is not None:
        import capo_elasticsearch_service.types.instance_count_limits

        out["instance_count_limits"] = (
            capo_elasticsearch_service.types.instance_count_limits._deserialize_json(
                data["InstanceCountLimits"]
            )
        )
    return out
