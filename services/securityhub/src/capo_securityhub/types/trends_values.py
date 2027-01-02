"""Generated from Smithy shape ``com.amazonaws.securityhub#TrendsValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.severity_trends_count


class TrendsValues(TypedDict, closed=True):
    severity_trends: NotRequired[
        "capo_securityhub.types.severity_trends_count.SeverityTrendsCount"
    ]
    """<p>The count of findings organized by severity level for this data point in the trend timeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TrendsValues:
    out: TrendsValues = {}  # type: ignore[typeddict-item]
    if data.get("SeverityTrends") is not None:
        import capo_securityhub.types.severity_trends_count

        out["severity_trends"] = (
            capo_securityhub.types.severity_trends_count._deserialize_json(
                data["SeverityTrends"]
            )
        )
    return out
