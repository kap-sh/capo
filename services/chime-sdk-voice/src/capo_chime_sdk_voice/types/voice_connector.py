"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#VoiceConnector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.boolean
    import capo_chime_sdk_voice.types.iso8601_timestamp
    import capo_chime_sdk_voice.types.network_type
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.string
    import capo_chime_sdk_voice.types.voice_connector_aws_region
    import capo_chime_sdk_voice.types.voice_connector_id
    import capo_chime_sdk_voice.types.voice_connector_integration_type
    import capo_chime_sdk_voice.types.voice_connector_name


class VoiceConnector(TypedDict, closed=True):
    voice_connector_id: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    ]
    """<p>The Voice Connector's ID.</p>"""
    aws_region: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_aws_region.VoiceConnectorAwsRegion"
    ]
    """<p>The AWS Region in which the Voice Connector is created. Default: us-east-1.</p>"""
    name: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_name.VoiceConnectorName"
    ]
    """<p>The Voice Connector's name.</p>"""
    outbound_host_name: NotRequired["capo_chime_sdk_voice.types.string.String"]
    """<p>The outbound host name for the Voice Connector.</p>"""
    require_encryption: NotRequired["capo_chime_sdk_voice.types.boolean.Boolean"]
    """<p>Enables or disables encryption for the Voice Connector.</p>"""
    created_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The Voice Connector's creation timestamp, in ISO 8601 format.</p>"""
    updated_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The Voice Connector's updated timestamp, in ISO 8601 format.</p>"""
    voice_connector_arn: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the Voice Connector.</p>"""
    integration_type: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_integration_type.VoiceConnectorIntegrationType"
    ]
    """<p>The connectors for use with Connect Customer.</p>"""
    network_type: NotRequired["capo_chime_sdk_voice.types.network_type.NetworkType"]
    """<p>The type of network for the Voice Connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VoiceConnector:
    out: VoiceConnector = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorId") is not None:
        out["voice_connector_id"] = data["VoiceConnectorId"]
    if data.get("AwsRegion") is not None:
        import capo_chime_sdk_voice.types.voice_connector_aws_region

        out["aws_region"] = (
            capo_chime_sdk_voice.types.voice_connector_aws_region._deserialize_json(
                data["AwsRegion"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("OutboundHostName") is not None:
        out["outbound_host_name"] = data["OutboundHostName"]
    if data.get("RequireEncryption") is not None:
        out["require_encryption"] = data["RequireEncryption"]
    if data.get("CreatedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["created_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["CreatedTimestamp"]
            )
        )
    if data.get("UpdatedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["updated_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["UpdatedTimestamp"]
            )
        )
    if data.get("VoiceConnectorArn") is not None:
        out["voice_connector_arn"] = data["VoiceConnectorArn"]
    if data.get("IntegrationType") is not None:
        import capo_chime_sdk_voice.types.voice_connector_integration_type

        out["integration_type"] = (
            capo_chime_sdk_voice.types.voice_connector_integration_type._deserialize_json(
                data["IntegrationType"]
            )
        )
    if data.get("NetworkType") is not None:
        import capo_chime_sdk_voice.types.network_type

        out["network_type"] = capo_chime_sdk_voice.types.network_type._deserialize_json(
            data["NetworkType"]
        )
    return out
