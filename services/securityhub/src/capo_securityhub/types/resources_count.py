"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesCount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.trends_value_count


class ResourcesCount(TypedDict, closed=True):
    all_resources: NotRequired[
        "capo_securityhub.types.trends_value_count.TrendsValueCount"
    ]
    """<p>The total count of all resources for the given time interval.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourcesCount:
    out: ResourcesCount = {}  # type: ignore[typeddict-item]
    if data.get("AllResources") is not None:
        out["all_resources"] = data["AllResources"]
    return out
