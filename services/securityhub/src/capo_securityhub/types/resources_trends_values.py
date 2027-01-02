"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesTrendsValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.resources_count


class ResourcesTrendsValues(TypedDict, closed=True):
    resources_count: NotRequired[
        "capo_securityhub.types.resources_count.ResourcesCount"
    ]
    """<p>The resource count statistics for this data point in the trend timeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourcesTrendsValues:
    out: ResourcesTrendsValues = {}  # type: ignore[typeddict-item]
    if data.get("ResourcesCount") is not None:
        import capo_securityhub.types.resources_count

        out["resources_count"] = (
            capo_securityhub.types.resources_count._deserialize_json(
                data["ResourcesCount"]
            )
        )
    return out
