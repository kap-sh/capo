"""Generated from Smithy shape ``com.amazonaws.securityhub#GetResourcesStatisticsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.group_by_results


class GetResourcesStatisticsV2Response(TypedDict, closed=True):
    group_by_results: NotRequired[
        "capo_securityhub.types.group_by_results.GroupByResults"
    ]
    """<p>The aggregated statistics about resources based on the specified grouping rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcesStatisticsV2Response:
    out: GetResourcesStatisticsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("GroupByResults") is not None:
        import capo_securityhub.types.group_by_results

        out["group_by_results"] = (
            capo_securityhub.types.group_by_results._deserialize_json(
                data["GroupByResults"]
            )
        )
    return out
