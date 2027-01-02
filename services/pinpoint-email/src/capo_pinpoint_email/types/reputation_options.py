"""Generated from Smithy shape ``com.amazonaws.pinpointemail#ReputationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.enabled
    import capo_pinpoint_email.types.last_fresh_start


class ReputationOptions(TypedDict, closed=True):
    reputation_metrics_enabled: "capo_pinpoint_email.types.enabled.Enabled"
    """<p>If <code>true</code>, tracking of reputation metrics is enabled for the configuration set. If <code>false</code>, tracking of reputation metrics is disabled for the configuration set.</p>"""
    last_fresh_start: NotRequired[
        "capo_pinpoint_email.types.last_fresh_start.LastFreshStart"
    ]
    """<p>The date and time (in Unix time) when the reputation metrics were last given a fresh start. When your account is given a fresh start, your reputation metrics are calculated starting from the date of the fresh start.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReputationOptions) -> dict:
    out: dict = {}
    out["ReputationMetricsEnabled"] = value.get("reputation_metrics_enabled", False)
    if "last_fresh_start" in value:
        import capo_pinpoint_email.types.last_fresh_start

        out["LastFreshStart"] = (
            capo_pinpoint_email.types.last_fresh_start._serialize_json(
                value["last_fresh_start"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ReputationOptions:
    out: ReputationOptions = {}  # type: ignore[typeddict-item]
    if data.get("ReputationMetricsEnabled") is not None:
        out["reputation_metrics_enabled"] = data["ReputationMetricsEnabled"]
    else:
        out["reputation_metrics_enabled"] = False
    if data.get("LastFreshStart") is not None:
        import capo_pinpoint_email.types.last_fresh_start

        out["last_fresh_start"] = (
            capo_pinpoint_email.types.last_fresh_start._deserialize_json(
                data["LastFreshStart"]
            )
        )
    return out
