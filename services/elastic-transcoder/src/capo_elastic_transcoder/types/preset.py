"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Preset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.audio_parameters
    import capo_elastic_transcoder.types.description
    import capo_elastic_transcoder.types.id
    import capo_elastic_transcoder.types.name
    import capo_elastic_transcoder.types.preset_container
    import capo_elastic_transcoder.types.preset_type
    import capo_elastic_transcoder.types.string
    import capo_elastic_transcoder.types.thumbnails
    import capo_elastic_transcoder.types.video_parameters


class Preset(TypedDict, closed=True):
    id: NotRequired["capo_elastic_transcoder.types.id.Id"]
    """<p>Identifier for the new preset. You use this value to get settings for the preset or to delete it.</p>"""
    arn: NotRequired["capo_elastic_transcoder.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the preset.</p>"""
    name: NotRequired["capo_elastic_transcoder.types.name.Name"]
    """<p>The name of the preset.</p>"""
    description: NotRequired["capo_elastic_transcoder.types.description.Description"]
    """<p>A description of the preset.</p>"""
    container: NotRequired[
        "capo_elastic_transcoder.types.preset_container.PresetContainer"
    ]
    """<p>The container type for the output file. Valid values include <code>flac</code>, <code>flv</code>, <code>fmp4</code>, <code>gif</code>, <code>mp3</code>, <code>mp4</code>, <code>mpg</code>, <code>mxf</code>, <code>oga</code>, <code>ogg</code>, <code>ts</code>, and <code>webm</code>.</p>"""
    audio: NotRequired["capo_elastic_transcoder.types.audio_parameters.AudioParameters"]
    """<p>A section of the response body that provides information about the audio preset values.</p>"""
    video: NotRequired["capo_elastic_transcoder.types.video_parameters.VideoParameters"]
    """<p>A section of the response body that provides information about the video preset values.</p>"""
    thumbnails: NotRequired["capo_elastic_transcoder.types.thumbnails.Thumbnails"]
    """<p>A section of the response body that provides information about the thumbnail preset values, if any.</p>"""
    type: NotRequired["capo_elastic_transcoder.types.preset_type.PresetType"]
    """<p>Whether the preset is a default preset provided by Elastic Transcoder (<code>System</code>) or a preset that you have defined (<code>Custom</code>).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Preset:
    out: Preset = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Container") is not None:
        out["container"] = data["Container"]
    if data.get("Audio") is not None:
        import capo_elastic_transcoder.types.audio_parameters

        out["audio"] = capo_elastic_transcoder.types.audio_parameters._deserialize_json(
            data["Audio"]
        )
    if data.get("Video") is not None:
        import capo_elastic_transcoder.types.video_parameters

        out["video"] = capo_elastic_transcoder.types.video_parameters._deserialize_json(
            data["Video"]
        )
    if data.get("Thumbnails") is not None:
        import capo_elastic_transcoder.types.thumbnails

        out["thumbnails"] = capo_elastic_transcoder.types.thumbnails._deserialize_json(
            data["Thumbnails"]
        )
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
