"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ForceEndpointErrorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.endpoint_error_conditions


class ForceEndpointErrorConfiguration(TypedDict, closed=True):
    endpoint_error_conditions: NotRequired[
        "capo_mediapackagev2.types.endpoint_error_conditions.EndpointErrorConditions"
    ]
    """<p>The failover conditions for the endpoint. The options are:</p> <ul> <li> <p> <code>STALE_MANIFEST</code> - The manifest stalled and there are no new segments or parts.</p> </li> <li> <p> <code>INCOMPLETE_MANIFEST</code> - There is a gap in the manifest.</p> </li> <li> <p> <code>MISSING_DRM_KEY</code> - Key rotation is enabled but we're unable to fetch the key for the current key period.</p> </li> <li> <p> <code>SLATE_INPUT</code> - The segments which contain slate content are considered to be missing content.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ForceEndpointErrorConfiguration) -> dict:
    out: dict = {}
    if "endpoint_error_conditions" in value:
        import capo_mediapackagev2.types.endpoint_error_conditions

        out["EndpointErrorConditions"] = (
            capo_mediapackagev2.types.endpoint_error_conditions._serialize_json(
                value["endpoint_error_conditions"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ForceEndpointErrorConfiguration:
    out: ForceEndpointErrorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EndpointErrorConditions") is not None:
        import capo_mediapackagev2.types.endpoint_error_conditions

        out["endpoint_error_conditions"] = (
            capo_mediapackagev2.types.endpoint_error_conditions._deserialize_json(
                data["EndpointErrorConditions"]
            )
        )
    return out
