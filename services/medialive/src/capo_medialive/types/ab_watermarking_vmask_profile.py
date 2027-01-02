"""Generated from Smithy shape ``com.amazonaws.medialive#AbWatermarkingVmaskProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__double_min1_max10
    import capo_medialive.types.__double_min34_max40
    import capo_medialive.types.__double_min40_max48
    import capo_medialive.types.__double_min_negative1_max5
    import capo_medialive.types.__integer_min_negative1
    import capo_medialive.types.ab_watermarking_frequency_mode
    import capo_medialive.types.ab_watermarking_vmask_preset


class AbWatermarkingVmaskProfile(TypedDict, closed=True):
    embedding_frequency: NotRequired["capo_medialive.types.__double.__double"]
    """The frequency at which watermarks will be embedded When frequencyMode is milliseconds, this field represents milliseconds When frequencyMode is frames or periodical, this field represents a frame count When frequencyMode is none, watermarking is disabled and this field will have no effect See the documentation for frequencyMode for more detail about how these values are used. It is recommended that this setting results in at least one watermarked frame per GOP."""
    frequency_mode: NotRequired[
        "capo_medialive.types.ab_watermarking_frequency_mode.AbWatermarkingFrequencyMode"
    ]
    """The frequency mode to use with the embeddingFrequency and initialOffset parameters. Default is milliseconds. 'none' - Periodic watermarking is disabled 'periodical' - The embeddingFrequency parameter specifies a regular distance (in frames) between embedded watermarks. It guarantees that each Nth frame is watermarked 'frames' - The embeddingFrequency parameter specifies the maximum interval between embedded watermarks in frames. At least one frame will be watermarked during the specified period. 'milliseconds' - The embeddingFrequency parameter specifies the maximum interval between embedded watermarks in milliseconds. At least one frame will be watermarked during the specified period."""
    initial_offset: NotRequired[
        "capo_medialive.types.__integer_min_negative1.__integerMinNegative1"
    ]
    """The initial offset for the first embedded watermark (in frames). This parameter is used for periodic watermarking only when frequencyMode is either "periodical" or "frames". The offset value cannot exceed the value of the embeddingFrequency parameter. Set this parameter to -1 if there are no particular preferences."""
    preset: NotRequired[
        "capo_medialive.types.ab_watermarking_vmask_preset.AbWatermarkingVmaskPreset"
    ]
    """The visibility mask preset. When set to "custom", the psnrLf, psnrHf, and strength values are used directly. Other presets use predefined PSNR and strength values."""
    psnr_hf: NotRequired["capo_medialive.types.__double_min34_max40.__doubleMin34Max40"]
    """The base PSNR value for high-frequency embedding. Controls watermark strength in textured/detailed areas of the frame. This value is required when preset is set to \"custom\""""
    psnr_lf: NotRequired["capo_medialive.types.__double_min40_max48.__doubleMin40Max48"]
    """The base PSNR value for low-frequency embedding. Controls watermark strength in smooth/flat areas of the frame. This value is required when preset is set to \"custom\""""
    scene_cut: NotRequired[
        "capo_medialive.types.__double_min_negative1_max5.__doubleMinNegative1Max5"
    ]
    """The number of frames after scene-cut to embed the watermark. Set to -1 to disable watermarking by scene-cut detection."""
    strength: NotRequired["capo_medialive.types.__double_min1_max10.__doubleMin1Max10"]
    """The visibility mask strength. Higher values provide stronger masking of the watermark in visually sensitive regions. This value is required when preset is set to \"custom\""""


# --- restJson1 ser/de ---
def _serialize_json(value: AbWatermarkingVmaskProfile) -> dict:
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
    if "frequency_mode" in value:
        import capo_medialive.types.ab_watermarking_frequency_mode

        out["frequencyMode"] = (
            capo_medialive.types.ab_watermarking_frequency_mode._serialize_json(
                value["frequency_mode"]
            )
        )
    if "initial_offset" in value:
        out["initialOffset"] = value["initial_offset"]
    if "preset" in value:
        import capo_medialive.types.ab_watermarking_vmask_preset

        out["preset"] = (
            capo_medialive.types.ab_watermarking_vmask_preset._serialize_json(
                value["preset"]
            )
        )
    if "psnr_hf" in value:
        out["psnrHf"] = (
            "NaN"
            if value["psnr_hf"] != value["psnr_hf"]
            else "Infinity"
            if value["psnr_hf"] == float("inf")
            else "-Infinity"
            if value["psnr_hf"] == float("-inf")
            else value["psnr_hf"]
        )
    if "psnr_lf" in value:
        out["psnrLf"] = (
            "NaN"
            if value["psnr_lf"] != value["psnr_lf"]
            else "Infinity"
            if value["psnr_lf"] == float("inf")
            else "-Infinity"
            if value["psnr_lf"] == float("-inf")
            else value["psnr_lf"]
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
    if "strength" in value:
        out["strength"] = (
            "NaN"
            if value["strength"] != value["strength"]
            else "Infinity"
            if value["strength"] == float("inf")
            else "-Infinity"
            if value["strength"] == float("-inf")
            else value["strength"]
        )
    return out


def _deserialize_json(data: dict) -> AbWatermarkingVmaskProfile:
    out: AbWatermarkingVmaskProfile = {}  # type: ignore[typeddict-item]
    if data.get("embeddingFrequency") is not None:
        out["embedding_frequency"] = float(data["embeddingFrequency"])
    if data.get("frequencyMode") is not None:
        import capo_medialive.types.ab_watermarking_frequency_mode

        out["frequency_mode"] = (
            capo_medialive.types.ab_watermarking_frequency_mode._deserialize_json(
                data["frequencyMode"]
            )
        )
    if data.get("initialOffset") is not None:
        out["initial_offset"] = data["initialOffset"]
    if data.get("preset") is not None:
        import capo_medialive.types.ab_watermarking_vmask_preset

        out["preset"] = (
            capo_medialive.types.ab_watermarking_vmask_preset._deserialize_json(
                data["preset"]
            )
        )
    if data.get("psnrHf") is not None:
        out["psnr_hf"] = float(data["psnrHf"])
    if data.get("psnrLf") is not None:
        out["psnr_lf"] = float(data["psnrLf"])
    if data.get("sceneCut") is not None:
        out["scene_cut"] = float(data["sceneCut"])
    if data.get("strength") is not None:
        out["strength"] = float(data["strength"])
    return out
