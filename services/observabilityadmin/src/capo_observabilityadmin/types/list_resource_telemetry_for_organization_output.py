"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ListResourceTelemetryForOrganizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.next_token
    import capo_observabilityadmin.types.telemetry_configurations


class ListResourceTelemetryForOrganizationOutput(TypedDict, closed=True):
    telemetry_configurations: NotRequired[
        "capo_observabilityadmin.types.telemetry_configurations.TelemetryConfigurations"
    ]
    """<p> A list of telemetry configurations for Amazon Web Services resources supported by telemetry config in the organization. </p>"""
    next_token: NotRequired["capo_observabilityadmin.types.next_token.NextToken"]
    """<p> The token for the next set of items to return. A previous call provides this token. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourceTelemetryForOrganizationOutput:
    out: ListResourceTelemetryForOrganizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("TelemetryConfigurations") is not None:
        import capo_observabilityadmin.types.telemetry_configurations

        out["telemetry_configurations"] = (
            capo_observabilityadmin.types.telemetry_configurations._deserialize_json(
                data["TelemetryConfigurations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
