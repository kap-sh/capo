"""Generated from Smithy shape ``com.amazonaws.mediaconnect#StandardDestinationEndpointConnectionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.endpoint_encryption_configuration
    import capo_mediaconnect.types.endpoint_encryption_type
    import capo_mediaconnect.types.source_endpoint_type


class StandardDestinationEndpointConnectionDetails(TypedDict, closed=True):
    source_ip_address: NotRequired["str"]
    """<p>The IP address of the source that is connected to the destination endpoint.</p>"""
    source_listener_port: NotRequired["int"]
    """<p>The port on which the source listens for the connection.</p>"""
    source_encryption_type: NotRequired[
        "capo_mediaconnect.types.endpoint_encryption_type.EndpointEncryptionType"
    ]
    """<p>The type of encryption that the source uses for the connection.</p>"""
    source_encryption_configuration: NotRequired[
        "capo_mediaconnect.types.endpoint_encryption_configuration.EndpointEncryptionConfiguration"
    ]
    source_endpoint_type: NotRequired[
        "capo_mediaconnect.types.source_endpoint_type.SourceEndpointType"
    ]
    """<p>The type of the connected source endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StandardDestinationEndpointConnectionDetails:
    out: StandardDestinationEndpointConnectionDetails = {}  # type: ignore[typeddict-item]
    if data.get("sourceIpAddress") is not None:
        out["source_ip_address"] = data["sourceIpAddress"]
    if data.get("sourceListenerPort") is not None:
        out["source_listener_port"] = data["sourceListenerPort"]
    if data.get("sourceEncryptionType") is not None:
        import capo_mediaconnect.types.endpoint_encryption_type

        out["source_encryption_type"] = (
            capo_mediaconnect.types.endpoint_encryption_type._deserialize_json(
                data["sourceEncryptionType"]
            )
        )
    if data.get("sourceEncryptionConfiguration") is not None:
        import capo_mediaconnect.types.endpoint_encryption_configuration

        out["source_encryption_configuration"] = (
            capo_mediaconnect.types.endpoint_encryption_configuration._deserialize_json(
                data["sourceEncryptionConfiguration"]
            )
        )
    if data.get("sourceEndpointType") is not None:
        import capo_mediaconnect.types.source_endpoint_type

        out["source_endpoint_type"] = (
            capo_mediaconnect.types.source_endpoint_type._deserialize_json(
                data["sourceEndpointType"]
            )
        )
    return out
