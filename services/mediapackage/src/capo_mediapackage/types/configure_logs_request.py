"""Generated from Smithy shape ``com.amazonaws.mediapackage#ConfigureLogsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.egress_access_logs
    import capo_mediapackage.types.ingress_access_logs


class ConfigureLogsRequest(TypedDict, closed=True):
    egress_access_logs: NotRequired[
        "capo_mediapackage.types.egress_access_logs.EgressAccessLogs"
    ]
    id: "capo_mediapackage.types.__string.__string"
    """The ID of the channel to log subscription."""
    ingress_access_logs: NotRequired[
        "capo_mediapackage.types.ingress_access_logs.IngressAccessLogs"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigureLogsRequest) -> dict:
    out: dict = {}
    if "egress_access_logs" in value:
        import capo_mediapackage.types.egress_access_logs

        out["egressAccessLogs"] = (
            capo_mediapackage.types.egress_access_logs._serialize_json(
                value["egress_access_logs"]
            )
        )
    if "ingress_access_logs" in value:
        import capo_mediapackage.types.ingress_access_logs

        out["ingressAccessLogs"] = (
            capo_mediapackage.types.ingress_access_logs._serialize_json(
                value["ingress_access_logs"]
            )
        )
    return out
