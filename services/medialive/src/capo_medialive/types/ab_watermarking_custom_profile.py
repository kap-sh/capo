"""Generated from Smithy shape ``com.amazonaws.medialive#AbWatermarkingCustomProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__double_min32_max46
    import capo_medialive.types.__double_min_negative1_max5
    import capo_medialive.types.__integer_min_negative1
    import capo_medialive.types.ab_watermarking_frequency_mode


class AbWatermarkingCustomProfile(TypedDict, closed=True):
    embedding_frequency: NotRequired["capo_medialive.types.__double.__double"]
    """The frequency at which watermarks will be embedded When frequencyMode is milliseconds, this field represents milliseconds When frequencyMode is frames or periodical, this field represents a frame count When frequencyMode is none, watermarking is disabled and this field will have no effect See the documentation for frequencyMode for more detail about how these values are used. It is recommended that this setting results in at least one watermarked frame per GOP."""
    scene_cut: NotRequired[
        "capo_medialive.types.__double_min_negative1_max5.__doubleMinNegative1Max5"
    ]
    """The number of frames after scene-cut to embed the watermark. Set to -1 to disable watermarking by scene-cut detection."""
    target_psnr: NotRequired[
        "capo_medialive.types.__double_min32_max46.__doubleMin32Max46"
    ]
    """The target PSNR of the watermarked frame"""
    frequency_mode: NotRequired[
        "capo_medialive.types.ab_watermarking_frequency_mode.AbWatermarkingFrequencyMode"
    ]
    """The frequency mode to use with the embeddingFrequency and initialOffset parameters. Default is milliseconds. 'none' - Periodic watermarking is disabled 'periodical' - The embeddingFrequency parameter specifies a regular distance (in frames) between embedded watermarks. It guarantees that each Nth frame is watermarked 'frames' - The embeddingFrequency parameter specifies the maximum interval between embedded watermarks in frames. At least one frame will be watermarked during the specified period. 'milliseconds' - The embeddingFrequency parameter specifies the maximum interval between embedded watermarks in milliseconds. At least one frame will be watermarked during the specified period."""
    initial_offset: NotRequired[
        "capo_medialive.types.__integer_min_negative1.__integerMinNegative1"
    ]
    """The initial offset for the first embedded watermark (in frames). This parameter is used for periodic watermarking only when frequencyMode is either "periodical" or "frames". The offset value cannot exceed the value of the embeddingFrequency parameter. Set this parameter to -1 if there are no particular preferences."""


# --- restJson1 ser/de ---
def _serialize_json(value: AbWatermarkingCustomProfile) -> dict:
    out: dict = {}
    if "embedding_frequency" in value:
        out["embeddingFrequency"] = (
            "NaN"
            if value["embedding_frequency"] != value["embedding_frequency"]
            else "Infinity"
            if value["embedding_frequency"] == float("inf")
            else "-Infinity"
            if value["embedding_frequency"] == float("-inf")
            else value["embedding_frequency"]
        )
    if "scene_cut" in value:
        out["sceneCut"] = (
            "NaN"
            if value["scene_cut"] != value["scene_cut"]
            else "Infinity"
            if value["scene_cut"] == float("inf")
            else "-Infinity"
            if value["scene_cut"] == float("-inf")
            else value["scene_cut"]
        )
    if "target_psnr" in value:
        out["targetPsnr"] = (
            "NaN"
            if value["target_psnr"] != value["target_psnr"]
            else "Infinity"
            if value["target_psnr"] == float("inf")
            else "-Infinity"
            if value["target_psnr"] == float("-inf")
            else value["target_psnr"]
        )
    if "frequency_mode" in value:
        import capo_medialive.types.ab_watermarking_frequency_mode

        out["frequencyMode"] = (
            capo_medialive.types.ab_watermarking_frequency_mode._serialize_json(
                value["frequency_mode"]
            )
        )
    if "initial_offset" in value:
        out["initialOffset"] = value["initial_offset"]
    return out


def _deserialize_json(data: dict) -> AbWatermarkingCustomProfile:
    out: AbWatermarkingCustomProfile = {}  # type: ignore[typeddict-item]
    if data.get("embeddingFrequency") is not None:
        out["embedding_frequency"] = float(data["embeddingFrequency"])
    if data.get("sceneCut") is not None:
        out["scene_cut"] = float(data["sceneCut"])
    if data.get("targetPsnr") is not None:
        out["target_psnr"] = float(data["targetPsnr"])
    if data.get("frequencyMode") is not None:
        import capo_medialive.types.ab_watermarking_frequency_mode

        out["frequency_mode"] = (
            capo_medialive.types.ab_watermarking_frequency_mode._deserialize_json(
                data["frequencyMode"]
            )
        )
    if data.get("initialOffset") is not None:
        out["initial_offset"] = data["initialOffset"]
    return out
