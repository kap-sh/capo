"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Artwork``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.digits_or_auto
    import capo_elastic_transcoder.types.encryption
    import capo_elastic_transcoder.types.jpg_or_png
    import capo_elastic_transcoder.types.padding_policy
    import capo_elastic_transcoder.types.sizing_policy
    import capo_elastic_transcoder.types.watermark_key


class Artwork(TypedDict, closed=True):
    input_key: NotRequired["capo_elastic_transcoder.types.watermark_key.WatermarkKey"]
    """<p>The name of the file to be used as album art. To determine which Amazon S3 bucket contains the specified file, Elastic Transcoder checks the pipeline specified by <code>PipelineId</code>; the <code>InputBucket</code> object in that pipeline identifies the bucket.</p> <p>If the file name includes a prefix, for example, <code>cooking/pie.jpg</code>, include the prefix in the key. If the file isn't in the specified bucket, Elastic Transcoder returns an error.</p>"""
    max_width: NotRequired["capo_elastic_transcoder.types.digits_or_auto.DigitsOrAuto"]
    """<p>The maximum width of the output album art in pixels. If you specify <code>auto</code>, Elastic Transcoder uses 600 as the default value. If you specify a numeric value, enter an even integer between 32 and 4096, inclusive.</p>"""
    max_height: NotRequired["capo_elastic_transcoder.types.digits_or_auto.DigitsOrAuto"]
    """<p>The maximum height of the output album art in pixels. If you specify <code>auto</code>, Elastic Transcoder uses 600 as the default value. If you specify a numeric value, enter an even integer between 32 and 3072, inclusive.</p>"""
    sizing_policy: NotRequired[
        "capo_elastic_transcoder.types.sizing_policy.SizingPolicy"
    ]
    """<p>Specify one of the following values to control scaling of the output album art:</p> <ul> <li> <p> <code>Fit:</code> Elastic Transcoder scales the output art so it matches the value that you specified in either <code>MaxWidth</code> or <code>MaxHeight</code> without exceeding the other value.</p> </li> <li> <p> <code>Fill:</code> Elastic Transcoder scales the output art so it matches the value that you specified in either <code>MaxWidth</code> or <code>MaxHeight</code> and matches or exceeds the other value. Elastic Transcoder centers the output art and then crops it in the dimension (if any) that exceeds the maximum value. </p> </li> <li> <p> <code>Stretch:</code> Elastic Transcoder stretches the output art to match the values that you specified for <code>MaxWidth</code> and <code>MaxHeight</code>. If the relative proportions of the input art and the output art are different, the output art will be distorted.</p> </li> <li> <p> <code>Keep:</code> Elastic Transcoder does not scale the output art. If either dimension of the input art exceeds the values that you specified for <code>MaxWidth</code> and <code>MaxHeight</code>, Elastic Transcoder crops the output art.</p> </li> <li> <p> <code>ShrinkToFit:</code> Elastic Transcoder scales the output art down so that its dimensions match the values that you specified for at least one of <code>MaxWidth</code> and <code>MaxHeight</code> without exceeding either value. If you specify this option, Elastic Transcoder does not scale the art up.</p> </li> <li> <p> <code>ShrinkToFill</code> Elastic Transcoder scales the output art down so that its dimensions match the values that you specified for at least one of <code>MaxWidth</code> and <code>MaxHeight</code> without dropping below either value. If you specify this option, Elastic Transcoder does not scale the art up.</p> </li> </ul>"""
    padding_policy: NotRequired[
        "capo_elastic_transcoder.types.padding_policy.PaddingPolicy"
    ]
    """<p>When you set <code>PaddingPolicy</code> to <code>Pad</code>, Elastic Transcoder may add white bars to the top and bottom and/or left and right sides of the output album art to make the total size of the output art match the values that you specified for <code>MaxWidth</code> and <code>MaxHeight</code>.</p>"""
    album_art_format: NotRequired["capo_elastic_transcoder.types.jpg_or_png.JpgOrPng"]
    """<p>The format of album art, if any. Valid formats are <code>.jpg</code> and <code>.png</code>.</p>"""
    encryption: NotRequired["capo_elastic_transcoder.types.encryption.Encryption"]
    """<p>The encryption settings, if any, that you want Elastic Transcoder to apply to your artwork.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Artwork) -> dict:
    out: dict = {}
    if "input_key" in value:
        out["InputKey"] = value["input_key"]
    if "max_width" in value:
        out["MaxWidth"] = value["max_width"]
    if "max_height" in value:
        out["MaxHeight"] = value["max_height"]
    if "sizing_policy" in value:
        out["SizingPolicy"] = value["sizing_policy"]
    if "padding_policy" in value:
        out["PaddingPolicy"] = value["padding_policy"]
    if "album_art_format" in value:
        out["AlbumArtFormat"] = value["album_art_format"]
    if "encryption" in value:
        import capo_elastic_transcoder.types.encryption

        out["Encryption"] = capo_elastic_transcoder.types.encryption._serialize_json(
            value["encryption"]
        )
    return out


def _deserialize_json(data: dict) -> Artwork:
    out: Artwork = {}  # type: ignore[typeddict-item]
    if data.get("InputKey") is not None:
        out["input_key"] = data["InputKey"]
    if data.get("MaxWidth") is not None:
        out["max_width"] = data["MaxWidth"]
    if data.get("MaxHeight") is not None:
        out["max_height"] = data["MaxHeight"]
    if data.get("SizingPolicy") is not None:
        out["sizing_policy"] = data["SizingPolicy"]
    if data.get("PaddingPolicy") is not None:
        out["padding_policy"] = data["PaddingPolicy"]
    if data.get("AlbumArtFormat") is not None:
        out["album_art_format"] = data["AlbumArtFormat"]
    if data.get("Encryption") is not None:
        import capo_elastic_transcoder.types.encryption

        out["encryption"] = capo_elastic_transcoder.types.encryption._deserialize_json(
            data["Encryption"]
        )
    return out
