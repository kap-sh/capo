"""Generated from Smithy shape ``com.amazonaws.securityhub#GetFindingStatisticsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.group_by_results


class GetFindingStatisticsV2Response(TypedDict, closed=True):
    group_by_results: NotRequired[
        "capo_securityhub.types.group_by_results.GroupByResults"
    ]
    """<p>Aggregated statistics about security findings based on specified grouping criteria.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFindingStatisticsV2Response:
    out: GetFindingStatisticsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("GroupByResults") is not None:
        import capo_securityhub.types.group_by_results

        out["group_by_results"] = (
            capo_securityhub.types.group_by_results._deserialize_json(
                data["GroupByResults"]
            )
        )
    return out
