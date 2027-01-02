"""Generated from Smithy shape ``com.amazonaws.opensearch#InstanceLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.instance_count_limits


class InstanceLimits(TypedDict, closed=True):
    instance_count_limits: NotRequired[
        "capo_opensearch.types.instance_count_limits.InstanceCountLimits"
    ]
    """<p>Limits on the number of instances that can be created for a given instance type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceLimits:
    out: InstanceLimits = {}  # type: ignore[typeddict-item]
    if data.get("InstanceCountLimits") is not None:
        import capo_opensearch.types.instance_count_limits

        out["instance_count_limits"] = (
            capo_opensearch.types.instance_count_limits._deserialize_json(
                data["InstanceCountLimits"]
            )
        )
    return out
