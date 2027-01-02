"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#CreateMediaStreamPipelineRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.client_request_token
    import capo_chime_sdk_media_pipelines.types.media_stream_sink_list
    import capo_chime_sdk_media_pipelines.types.media_stream_source_list
    import capo_chime_sdk_media_pipelines.types.tag_list


class CreateMediaStreamPipelineRequest(TypedDict, closed=True):
    sources: "capo_chime_sdk_media_pipelines.types.media_stream_source_list.MediaStreamSourceList"
    """<p>The data sources for the media pipeline.</p>"""
    sinks: "capo_chime_sdk_media_pipelines.types.media_stream_sink_list.MediaStreamSinkList"
    """<p>The data sink for the media pipeline.</p>"""
    client_request_token: NotRequired[
        "capo_chime_sdk_media_pipelines.types.client_request_token.ClientRequestToken"
    ]
    """<p>The token assigned to the client making the request.</p>"""
    tags: NotRequired["capo_chime_sdk_media_pipelines.types.tag_list.TagList"]
    """<p>The tags assigned to the media pipeline.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMediaStreamPipelineRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_media_pipelines.types.media_stream_source_list

    out["Sources"] = (
        capo_chime_sdk_media_pipelines.types.media_stream_source_list._serialize_json(
            value["sources"]
        )
    )
    import capo_chime_sdk_media_pipelines.types.media_stream_sink_list

    out["Sinks"] = (
        capo_chime_sdk_media_pipelines.types.media_stream_sink_list._serialize_json(
            value["sinks"]
        )
    )
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "tags" in value:
        import capo_chime_sdk_media_pipelines.types.tag_list

        out["Tags"] = capo_chime_sdk_media_pipelines.types.tag_list._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateMediaStreamPipelineRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sources" in value:
        import capo_chime_sdk_media_pipelines.types.media_stream_source_list

        out["sources"] = (
            capo_chime_sdk_media_pipelines.types.media_stream_source_list._redact_sensitive(
                value["sources"]
            )
        )
    if "sinks" in value:
        import capo_chime_sdk_media_pipelines.types.media_stream_sink_list

        out["sinks"] = (
            capo_chime_sdk_media_pipelines.types.media_stream_sink_list._redact_sensitive(
                value["sinks"]
            )
        )
    if "client_request_token" in value:
        out["client_request_token"] = "*** Sensitive Data Redacted ***"
    return out
