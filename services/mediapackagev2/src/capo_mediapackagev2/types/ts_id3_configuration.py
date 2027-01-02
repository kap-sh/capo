"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#TsId3Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.sample_aes_audio_setup_information_tag


class TsId3Configuration(TypedDict, closed=True):
    sample_aes_audio_setup_information_tag: NotRequired[
        "capo_mediapackagev2.types.sample_aes_audio_setup_information_tag.SampleAesAudioSetupInformationTag"
    ]
    """<p>Specifies which ID3 tag at the start of each SAMPLE-AES packed-audio segment carries the SAMPLE-AES audio setup information (the <code>com.apple.streaming.audioDescription</code> PRIV frame). The first ID3 tag always carries the transport stream timestamp (the <code>com.apple.streaming.transportStreamTimestamp</code> PRIV frame). MediaPackage doesn't change input ID3 tags that it passes through, or merge them into this tag.</p> <p>The allowed values are:</p> <ul> <li> <p> <code>SEPARATE</code> – MediaPackage writes the audio setup information in its own ID3 tag, after the tag that holds the transport stream timestamp. This is the default.</p> </li> <li> <p> <code>COMBINED_WITH_TIMESTAMP</code> – MediaPackage writes the audio setup information in the same ID3 tag as the transport stream timestamp, after it. Use this value for players that read only the first ID3 tag of a segment.</p> </li> </ul> <p>You can set <code>COMBINED_WITH_TIMESTAMP</code> only on origin endpoints with a <code>ContainerType</code> of <code>TS</code> on channels with an <code>InputType</code> of <code>HLS</code>. Otherwise, the request fails with a validation error. <code>SEPARATE</code> is accepted on any origin endpoint.</p> <p>When you update this setting, segments that MediaPackage creates after the update takes effect use the new layout.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/mediapackage/latest/userguide/endpoints-create.html#endpoints-segment">Segment settings</a> in the <i>Elemental MediaPackage v2 User Guide</i>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TsId3Configuration) -> dict:
    out: dict = {}
    if "sample_aes_audio_setup_information_tag" in value:
        import capo_mediapackagev2.types.sample_aes_audio_setup_information_tag

        out["SampleAesAudioSetupInformationTag"] = (
            capo_mediapackagev2.types.sample_aes_audio_setup_information_tag._serialize_json(
                value["sample_aes_audio_setup_information_tag"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TsId3Configuration:
    out: TsId3Configuration = {}  # type: ignore[typeddict-item]
    if data.get("SampleAesAudioSetupInformationTag") is not None:
        import capo_mediapackagev2.types.sample_aes_audio_setup_information_tag

        out["sample_aes_audio_setup_information_tag"] = (
            capo_mediapackagev2.types.sample_aes_audio_setup_information_tag._deserialize_json(
                data["SampleAesAudioSetupInformationTag"]
            )
        )
    return out
