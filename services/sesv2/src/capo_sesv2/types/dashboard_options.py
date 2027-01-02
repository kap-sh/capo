"""Generated from Smithy shape ``com.amazonaws.sesv2#DashboardOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.feature_status


class DashboardOptions(TypedDict, closed=True):
    engagement_metrics: NotRequired["capo_sesv2.types.feature_status.FeatureStatus"]
    """<p>Specifies the status of your VDM engagement metrics collection. Can be one of the following:</p> <ul> <li> <p> <code>ENABLED</code> – Amazon SES enables engagement metrics for the configuration set.</p> </li> <li> <p> <code>DISABLED</code> – Amazon SES disables engagement metrics for the configuration set.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DashboardOptions) -> dict:
    out: dict = {}
    if "engagement_metrics" in value:
        import capo_sesv2.types.feature_status

        out["EngagementMetrics"] = capo_sesv2.types.feature_status._serialize_json(
            value["engagement_metrics"]
        )
    return out


def _deserialize_json(data: dict) -> DashboardOptions:
    out: DashboardOptions = {}  # type: ignore[typeddict-item]
    if data.get("EngagementMetrics") is not None:
        import capo_sesv2.types.feature_status

        out["engagement_metrics"] = capo_sesv2.types.feature_status._deserialize_json(
            data["EngagementMetrics"]
        )
    return out
