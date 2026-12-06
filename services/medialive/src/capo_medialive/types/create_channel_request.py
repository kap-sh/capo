"""Generated from Smithy shape ``com.amazonaws.medialive#CreateChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__boolean
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__list_of_input_attachment
    import capo_medialive.types.__list_of_output_destination
    import capo_medialive.types.__string
    import capo_medialive.types.anywhere_settings
    import capo_medialive.types.cdi_input_specification
    import capo_medialive.types.channel_class
    import capo_medialive.types.channel_engine_version_request
    import capo_medialive.types.encoder_settings
    import capo_medialive.types.inference_settings
    import capo_medialive.types.input_specification
    import capo_medialive.types.jpeg_xs_input_specification
    import capo_medialive.types.linked_channel_settings
    import capo_medialive.types.log_level
    import capo_medialive.types.maintenance_create_settings
    import capo_medialive.types.tags
    import capo_medialive.types.vpc_output_settings


class CreateChannelRequest(TypedDict, closed=True):
    cdi_input_specification: NotRequired[
        "capo_medialive.types.cdi_input_specification.CdiInputSpecification"
    ]
    """Specification of CDI inputs for this channel"""
    channel_class: NotRequired["capo_medialive.types.channel_class.ChannelClass"]
    """The class for this channel. STANDARD for a channel with two pipelines or SINGLE_PIPELINE for a channel with one pipeline."""
    destinations: NotRequired[
        "capo_medialive.types.__list_of_output_destination.__listOfOutputDestination"
    ]
    encoder_settings: NotRequired[
        "capo_medialive.types.encoder_settings.EncoderSettings"
    ]
    input_attachments: NotRequired[
        "capo_medialive.types.__list_of_input_attachment.__listOfInputAttachment"
    ]
    """List of input attachments for channel."""
    input_specification: NotRequired[
        "capo_medialive.types.input_specification.InputSpecification"
    ]
    """Specification of network and file inputs for this channel"""
    log_level: NotRequired["capo_medialive.types.log_level.LogLevel"]
    """The log level to write to CloudWatch Logs."""
    maintenance: NotRequired[
        "capo_medialive.types.maintenance_create_settings.MaintenanceCreateSettings"
    ]
    """Maintenance settings for this channel."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """Name of channel."""
    request_id: NotRequired["capo_medialive.types.__string.__string"]
    """Unique request ID to be specified. This is needed to prevent retries from creating multiple resources."""
    reserved: NotRequired["capo_medialive.types.__string.__string"]
    """Deprecated field that's only usable by whitelisted customers."""
    role_arn: NotRequired["capo_medialive.types.__string.__string"]
    """An optional Amazon Resource Name (ARN) of the role to assume when running the Channel."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""
    vpc: NotRequired["capo_medialive.types.vpc_output_settings.VpcOutputSettings"]
    """Settings for the VPC outputs"""
    anywhere_settings: NotRequired[
        "capo_medialive.types.anywhere_settings.AnywhereSettings"
    ]
    """The Elemental Anywhere settings for this channel."""
    channel_engine_version: NotRequired[
        "capo_medialive.types.channel_engine_version_request.ChannelEngineVersionRequest"
    ]
    """The desired engine version for this channel."""
    dry_run: NotRequired["capo_medialive.types.__boolean.__boolean"]
    linked_channel_settings: NotRequired[
        "capo_medialive.types.linked_channel_settings.LinkedChannelSettings"
    ]
    """The linked channel settings for the channel."""
    channel_security_groups: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of IDs for all the Input Security Groups attached to the channel."""
    inference_settings: NotRequired[
        "capo_medialive.types.inference_settings.InferenceSettings"
    ]
    """Include this setting to include Elemental Inference features in this channel."""
    jpeg_xs_input_specification: NotRequired[
        "capo_medialive.types.jpeg_xs_input_specification.JpegXsInputSpecification"
    ]
    """Specification of the JPEG XS (TR-07) input for this channel. Set this field instead of inputSpecification when the channel ingests JPEG XS video in an MPEG-2 transport stream. Every input attached to the channel must be a MEDIACONNECT or MEDIACONNECT_ROUTER input. You can't set this field together with inputSpecification or cdiInputSpecification, on a MediaLive Anywhere channel, or on a channel that has a multiplex output destination."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateChannelRequest) -> dict:
    out: dict = {}
    if "cdi_input_specification" in value:
        import capo_medialive.types.cdi_input_specification

        out["cdiInputSpecification"] = (
            capo_medialive.types.cdi_input_specification.serialize_json(
                value["cdi_input_specification"]
            )
        )
    if "channel_class" in value:
        import capo_medialive.types.channel_class

        out["channelClass"] = capo_medialive.types.channel_class.serialize_json(
            value["channel_class"]
        )
    if "destinations" in value:
        import capo_medialive.types.__list_of_output_destination

        out["destinations"] = (
            capo_medialive.types.__list_of_output_destination.serialize_json(
                value["destinations"]
            )
        )
    if "encoder_settings" in value:
        import capo_medialive.types.encoder_settings

        out["encoderSettings"] = capo_medialive.types.encoder_settings.serialize_json(
            value["encoder_settings"]
        )
    if "input_attachments" in value:
        import capo_medialive.types.__list_of_input_attachment

        out["inputAttachments"] = (
            capo_medialive.types.__list_of_input_attachment.serialize_json(
                value["input_attachments"]
            )
        )
    if "input_specification" in value:
        import capo_medialive.types.input_specification

        out["inputSpecification"] = (
            capo_medialive.types.input_specification.serialize_json(
                value["input_specification"]
            )
        )
    if "log_level" in value:
        import capo_medialive.types.log_level

        out["logLevel"] = capo_medialive.types.log_level.serialize_json(
            value["log_level"]
        )
    if "maintenance" in value:
        import capo_medialive.types.maintenance_create_settings

        out["maintenance"] = (
            capo_medialive.types.maintenance_create_settings.serialize_json(
                value["maintenance"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "request_id" in value:
        out["requestId"] = value["request_id"]
    if "reserved" in value:
        out["reserved"] = value["reserved"]
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "tags" in value:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags.serialize_json(value["tags"])
    if "vpc" in value:
        import capo_medialive.types.vpc_output_settings

        out["vpc"] = capo_medialive.types.vpc_output_settings.serialize_json(
            value["vpc"]
        )
    if "anywhere_settings" in value:
        import capo_medialive.types.anywhere_settings

        out["anywhereSettings"] = capo_medialive.types.anywhere_settings.serialize_json(
            value["anywhere_settings"]
        )
    if "channel_engine_version" in value:
        import capo_medialive.types.channel_engine_version_request

        out["channelEngineVersion"] = (
            capo_medialive.types.channel_engine_version_request.serialize_json(
                value["channel_engine_version"]
            )
        )
    if "dry_run" in value:
        out["dryRun"] = value["dry_run"]
    if "linked_channel_settings" in value:
        import capo_medialive.types.linked_channel_settings

        out["linkedChannelSettings"] = (
            capo_medialive.types.linked_channel_settings.serialize_json(
                value["linked_channel_settings"]
            )
        )
    if "channel_security_groups" in value:
        import capo_medialive.types.__list_of__string

        out["channelSecurityGroups"] = (
            capo_medialive.types.__list_of__string.serialize_json(
                value["channel_security_groups"]
            )
        )
    if "inference_settings" in value:
        import capo_medialive.types.inference_settings

        out["inferenceSettings"] = (
            capo_medialive.types.inference_settings.serialize_json(
                value["inference_settings"]
            )
        )
    if "jpeg_xs_input_specification" in value:
        import capo_medialive.types.jpeg_xs_input_specification

        out["jpegXsInputSpecification"] = (
            capo_medialive.types.jpeg_xs_input_specification.serialize_json(
                value["jpeg_xs_input_specification"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateChannelRequest:
    out: CreateChannelRequest = {}  # type: ignore[typeddict-item]
    if data.get("cdiInputSpecification") is not None:
        import capo_medialive.types.cdi_input_specification

        out["cdi_input_specification"] = (
            capo_medialive.types.cdi_input_specification.deserialize_json(
                data["cdiInputSpecification"]
            )
        )
    if data.get("channelClass") is not None:
        import capo_medialive.types.channel_class

        out["channel_class"] = capo_medialive.types.channel_class.deserialize_json(
            data["channelClass"]
        )
    if data.get("destinations") is not None:
        import capo_medialive.types.__list_of_output_destination

        out["destinations"] = (
            capo_medialive.types.__list_of_output_destination.deserialize_json(
                data["destinations"]
            )
        )
    if data.get("encoderSettings") is not None:
        import capo_medialive.types.encoder_settings

        out["encoder_settings"] = (
            capo_medialive.types.encoder_settings.deserialize_json(
                data["encoderSettings"]
            )
        )
    if data.get("inputAttachments") is not None:
        import capo_medialive.types.__list_of_input_attachment

        out["input_attachments"] = (
            capo_medialive.types.__list_of_input_attachment.deserialize_json(
                data["inputAttachments"]
            )
        )
    if data.get("inputSpecification") is not None:
        import capo_medialive.types.input_specification

        out["input_specification"] = (
            capo_medialive.types.input_specification.deserialize_json(
                data["inputSpecification"]
            )
        )
    if data.get("logLevel") is not None:
        import capo_medialive.types.log_level

        out["log_level"] = capo_medialive.types.log_level.deserialize_json(
            data["logLevel"]
        )
    if data.get("maintenance") is not None:
        import capo_medialive.types.maintenance_create_settings

        out["maintenance"] = (
            capo_medialive.types.maintenance_create_settings.deserialize_json(
                data["maintenance"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("reserved") is not None:
        out["reserved"] = data["reserved"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("tags") is not None:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags.deserialize_json(data["tags"])
    if data.get("vpc") is not None:
        import capo_medialive.types.vpc_output_settings

        out["vpc"] = capo_medialive.types.vpc_output_settings.deserialize_json(
            data["vpc"]
        )
    if data.get("anywhereSettings") is not None:
        import capo_medialive.types.anywhere_settings

        out["anywhere_settings"] = (
            capo_medialive.types.anywhere_settings.deserialize_json(
                data["anywhereSettings"]
            )
        )
    if data.get("channelEngineVersion") is not None:
        import capo_medialive.types.channel_engine_version_request

        out["channel_engine_version"] = (
            capo_medialive.types.channel_engine_version_request.deserialize_json(
                data["channelEngineVersion"]
            )
        )
    if data.get("dryRun") is not None:
        out["dry_run"] = data["dryRun"]
    if data.get("linkedChannelSettings") is not None:
        import capo_medialive.types.linked_channel_settings

        out["linked_channel_settings"] = (
            capo_medialive.types.linked_channel_settings.deserialize_json(
                data["linkedChannelSettings"]
            )
        )
    if data.get("channelSecurityGroups") is not None:
        import capo_medialive.types.__list_of__string

        out["channel_security_groups"] = (
            capo_medialive.types.__list_of__string.deserialize_json(
                data["channelSecurityGroups"]
            )
        )
    if data.get("inferenceSettings") is not None:
        import capo_medialive.types.inference_settings

        out["inference_settings"] = (
            capo_medialive.types.inference_settings.deserialize_json(
                data["inferenceSettings"]
            )
        )
    if data.get("jpegXsInputSpecification") is not None:
        import capo_medialive.types.jpeg_xs_input_specification

        out["jpeg_xs_input_specification"] = (
            capo_medialive.types.jpeg_xs_input_specification.deserialize_json(
                data["jpegXsInputSpecification"]
            )
        )
    return out
