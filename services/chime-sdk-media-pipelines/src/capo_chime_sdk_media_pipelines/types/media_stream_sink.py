"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#MediaStreamSink``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.arn
    import capo_chime_sdk_media_pipelines.types.media_stream_pipeline_sink_type
    import capo_chime_sdk_media_pipelines.types.media_stream_type
    import capo_chime_sdk_media_pipelines.types.reserved_stream_capacity


class MediaStreamSink(TypedDict, closed=True):
    sink_arn: "capo_chime_sdk_media_pipelines.types.arn.Arn"
    """<p>The ARN of the Kinesis Video Stream pool returned by the <a>CreateMediaPipelineKinesisVideoStreamPool</a> API.</p>"""
    sink_type: "capo_chime_sdk_media_pipelines.types.media_stream_pipeline_sink_type.MediaStreamPipelineSinkType"
    """<p>The media stream sink's type.</p>"""
    reserved_stream_capacity: "capo_chime_sdk_media_pipelines.types.reserved_stream_capacity.ReservedStreamCapacity"
    """<p>Specifies the number of streams that the sink can accept.</p>"""
    media_stream_type: (
        "capo_chime_sdk_media_pipelines.types.media_stream_type.MediaStreamType"
    )
    """<p>The media stream sink's media stream type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaStreamSink) -> dict:
    out: dict = {}
    out["SinkArn"] = value["sink_arn"]
    import capo_chime_sdk_media_pipelines.types.media_stream_pipeline_sink_type

    out["SinkType"] = (
        capo_chime_sdk_media_pipelines.types.media_stream_pipeline_sink_type._serialize_json(
            value["sink_type"]
        )
    )
    out["ReservedStreamCapacity"] = value["reserved_stream_capacity"]
    import capo_chime_sdk_media_pipelines.types.media_stream_type

    out["MediaStreamType"] = (
        capo_chime_sdk_media_pipelines.types.media_stream_type._serialize_json(
            value["media_stream_type"]
        )
    )
    return out


def _deserialize_json(data: dict) -> MediaStreamSink:
    out: MediaStreamSink = {}  # type: ignore[typeddict-item]
    if data.get("SinkArn") is not None:
        out["sink_arn"] = data["SinkArn"]
    else:
        out["sink_arn"] = ""
    if data.get("SinkType") is not None:
        import capo_chime_sdk_media_pipelines.types.media_stream_pipeline_sink_type

        out["sink_type"] = (
            capo_chime_sdk_media_pipelines.types.media_stream_pipeline_sink_type._deserialize_json(
                data["SinkType"]
            )
        )
    else:
        import typing

        out["sink_type"] = typing.cast(
            "capo_chime_sdk_media_pipelines.types.media_stream_pipeline_sink_type.MediaStreamPipelineSinkType",
            "",
        )
    if data.get("ReservedStreamCapacity") is not None:
        out["reserved_stream_capacity"] = data["ReservedStreamCapacity"]
    else:
        out["reserved_stream_capacity"] = 0
    if data.get("MediaStreamType") is not None:
        import capo_chime_sdk_media_pipelines.types.media_stream_type

        out["media_stream_type"] = (
            capo_chime_sdk_media_pipelines.types.media_stream_type._deserialize_json(
                data["MediaStreamType"]
            )
        )
    else:
        import typing

        out["media_stream_type"] = typing.cast(
            "capo_chime_sdk_media_pipelines.types.media_stream_type.MediaStreamType", ""
        )
    return out


def _redact_sensitive(value: MediaStreamSink) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sink_arn" in value:
        out["sink_arn"] = "*** Sensitive Data Redacted ***"
    return out
