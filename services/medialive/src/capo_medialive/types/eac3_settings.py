"""Generated from Smithy shape ``com.amazonaws.medialive#Eac3Settings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__integer_min1_max31
    import capo_medialive.types.eac3_attenuation_control
    import capo_medialive.types.eac3_bitstream_mode
    import capo_medialive.types.eac3_coding_mode
    import capo_medialive.types.eac3_dc_filter
    import capo_medialive.types.eac3_drc_line
    import capo_medialive.types.eac3_drc_rf
    import capo_medialive.types.eac3_lfe_control
    import capo_medialive.types.eac3_lfe_filter
    import capo_medialive.types.eac3_metadata_control
    import capo_medialive.types.eac3_passthrough_control
    import capo_medialive.types.eac3_phase_control
    import capo_medialive.types.eac3_stereo_downmix
    import capo_medialive.types.eac3_surround_ex_mode
    import capo_medialive.types.eac3_surround_mode


class Eac3Settings(TypedDict, closed=True):
    attenuation_control: NotRequired[
        "capo_medialive.types.eac3_attenuation_control.Eac3AttenuationControl"
    ]
    """When set to attenuate3Db, applies a 3 dB attenuation to the surround channels. Only used for 3/2 coding mode."""
    bitrate: NotRequired["capo_medialive.types.__double.__double"]
    """Average bitrate in bits/second. Valid bitrates depend on the coding mode."""
    bitstream_mode: NotRequired[
        "capo_medialive.types.eac3_bitstream_mode.Eac3BitstreamMode"
    ]
    """Specifies the bitstream mode (bsmod) for the emitted E-AC-3 stream. See ATSC A/52-2012 (Annex E) for background on these values."""
    coding_mode: NotRequired["capo_medialive.types.eac3_coding_mode.Eac3CodingMode"]
    """Dolby Digital Plus coding mode. Determines number of channels."""
    dc_filter: NotRequired["capo_medialive.types.eac3_dc_filter.Eac3DcFilter"]
    """When set to enabled, activates a DC highpass filter for all input channels."""
    dialnorm: NotRequired[
        "capo_medialive.types.__integer_min1_max31.__integerMin1Max31"
    ]
    """Sets the dialnorm for the output. If blank and input audio is Dolby Digital Plus, dialnorm will be passed through."""
    drc_line: NotRequired["capo_medialive.types.eac3_drc_line.Eac3DrcLine"]
    """Sets the Dolby dynamic range compression profile."""
    drc_rf: NotRequired["capo_medialive.types.eac3_drc_rf.Eac3DrcRf"]
    """Sets the profile for heavy Dolby dynamic range compression, ensures that the instantaneous signal peaks do not exceed specified levels."""
    lfe_control: NotRequired["capo_medialive.types.eac3_lfe_control.Eac3LfeControl"]
    """When encoding 3/2 audio, setting to lfe enables the LFE channel"""
    lfe_filter: NotRequired["capo_medialive.types.eac3_lfe_filter.Eac3LfeFilter"]
    """When set to enabled, applies a 120Hz lowpass filter to the LFE channel prior to encoding. Only valid with codingMode32 coding mode."""
    lo_ro_center_mix_level: NotRequired["capo_medialive.types.__double.__double"]
    """Left only/Right only center mix level. Only used for 3/2 coding mode."""
    lo_ro_surround_mix_level: NotRequired["capo_medialive.types.__double.__double"]
    """Left only/Right only surround mix level. Only used for 3/2 coding mode."""
    lt_rt_center_mix_level: NotRequired["capo_medialive.types.__double.__double"]
    """Left total/Right total center mix level. Only used for 3/2 coding mode."""
    lt_rt_surround_mix_level: NotRequired["capo_medialive.types.__double.__double"]
    """Left total/Right total surround mix level. Only used for 3/2 coding mode."""
    metadata_control: NotRequired[
        "capo_medialive.types.eac3_metadata_control.Eac3MetadataControl"
    ]
    """When set to followInput, encoder metadata will be sourced from the DD, DD+, or DolbyE decoder that supplied this audio data. If audio was not supplied from one of these streams, then the static metadata settings will be used."""
    passthrough_control: NotRequired[
        "capo_medialive.types.eac3_passthrough_control.Eac3PassthroughControl"
    ]
    """When set to whenPossible, input DD+ audio will be passed through if it is present on the input. This detection is dynamic over the life of the transcode. Inputs that alternate between DD+ and non-DD+ content will have a consistent DD+ output as the system alternates between passthrough and encoding."""
    phase_control: NotRequired[
        "capo_medialive.types.eac3_phase_control.Eac3PhaseControl"
    ]
    """When set to shift90Degrees, applies a 90-degree phase shift to the surround channels. Only used for 3/2 coding mode."""
    stereo_downmix: NotRequired[
        "capo_medialive.types.eac3_stereo_downmix.Eac3StereoDownmix"
    ]
    """Stereo downmix preference. Only used for 3/2 coding mode."""
    surround_ex_mode: NotRequired[
        "capo_medialive.types.eac3_surround_ex_mode.Eac3SurroundExMode"
    ]
    """When encoding 3/2 audio, sets whether an extra center back surround channel is matrix encoded into the left and right surround channels."""
    surround_mode: NotRequired[
        "capo_medialive.types.eac3_surround_mode.Eac3SurroundMode"
    ]
    """When encoding 2/0 audio, sets whether Dolby Surround is matrix encoded into the two channels."""


# --- restJson1 ser/de ---
def _serialize_json(value: Eac3Settings) -> dict:
    out: dict = {}
    if "attenuation_control" in value:
        import capo_medialive.types.eac3_attenuation_control

        out["attenuationControl"] = (
            capo_medialive.types.eac3_attenuation_control._serialize_json(
                value["attenuation_control"]
            )
        )
    if "bitrate" in value:
        out["bitrate"] = (
            "NaN"
            if value["bitrate"] != value["bitrate"]
            else "Infinity"
            if value["bitrate"] == float("inf")
            else "-Infinity"
            if value["bitrate"] == float("-inf")
            else value["bitrate"]
        )
    if "bitstream_mode" in value:
        import capo_medialive.types.eac3_bitstream_mode

        out["bitstreamMode"] = capo_medialive.types.eac3_bitstream_mode._serialize_json(
            value["bitstream_mode"]
        )
    if "coding_mode" in value:
        import capo_medialive.types.eac3_coding_mode

        out["codingMode"] = capo_medialive.types.eac3_coding_mode._serialize_json(
            value["coding_mode"]
        )
    if "dc_filter" in value:
        import capo_medialive.types.eac3_dc_filter

        out["dcFilter"] = capo_medialive.types.eac3_dc_filter._serialize_json(
            value["dc_filter"]
        )
    if "dialnorm" in value:
        out["dialnorm"] = value["dialnorm"]
    if "drc_line" in value:
        import capo_medialive.types.eac3_drc_line

        out["drcLine"] = capo_medialive.types.eac3_drc_line._serialize_json(
            value["drc_line"]
        )
    if "drc_rf" in value:
        import capo_medialive.types.eac3_drc_rf

        out["drcRf"] = capo_medialive.types.eac3_drc_rf._serialize_json(value["drc_rf"])
    if "lfe_control" in value:
        import capo_medialive.types.eac3_lfe_control

        out["lfeControl"] = capo_medialive.types.eac3_lfe_control._serialize_json(
            value["lfe_control"]
        )
    if "lfe_filter" in value:
        import capo_medialive.types.eac3_lfe_filter

        out["lfeFilter"] = capo_medialive.types.eac3_lfe_filter._serialize_json(
            value["lfe_filter"]
        )
    if "lo_ro_center_mix_level" in value:
        out["loRoCenterMixLevel"] = (
            "NaN"
            if value["lo_ro_center_mix_level"] != value["lo_ro_center_mix_level"]
            else "Infinity"
            if value["lo_ro_center_mix_level"] == float("inf")
            else "-Infinity"
            if value["lo_ro_center_mix_level"] == float("-inf")
            else value["lo_ro_center_mix_level"]
        )
    if "lo_ro_surround_mix_level" in value:
        out["loRoSurroundMixLevel"] = (
            "NaN"
            if value["lo_ro_surround_mix_level"] != value["lo_ro_surround_mix_level"]
            else "Infinity"
            if value["lo_ro_surround_mix_level"] == float("inf")
            else "-Infinity"
            if value["lo_ro_surround_mix_level"] == float("-inf")
            else value["lo_ro_surround_mix_level"]
        )
    if "lt_rt_center_mix_level" in value:
        out["ltRtCenterMixLevel"] = (
            "NaN"
            if value["lt_rt_center_mix_level"] != value["lt_rt_center_mix_level"]
            else "Infinity"
            if value["lt_rt_center_mix_level"] == float("inf")
            else "-Infinity"
            if value["lt_rt_center_mix_level"] == float("-inf")
            else value["lt_rt_center_mix_level"]
        )
    if "lt_rt_surround_mix_level" in value:
        out["ltRtSurroundMixLevel"] = (
            "NaN"
            if value["lt_rt_surround_mix_level"] != value["lt_rt_surround_mix_level"]
            else "Infinity"
            if value["lt_rt_surround_mix_level"] == float("inf")
            else "-Infinity"
            if value["lt_rt_surround_mix_level"] == float("-inf")
            else value["lt_rt_surround_mix_level"]
        )
    if "metadata_control" in value:
        import capo_medialive.types.eac3_metadata_control

        out["metadataControl"] = (
            capo_medialive.types.eac3_metadata_control._serialize_json(
                value["metadata_control"]
            )
        )
    if "passthrough_control" in value:
        import capo_medialive.types.eac3_passthrough_control

        out["passthroughControl"] = (
            capo_medialive.types.eac3_passthrough_control._serialize_json(
                value["passthrough_control"]
            )
        )
    if "phase_control" in value:
        import capo_medialive.types.eac3_phase_control

        out["phaseControl"] = capo_medialive.types.eac3_phase_control._serialize_json(
            value["phase_control"]
        )
    if "stereo_downmix" in value:
        import capo_medialive.types.eac3_stereo_downmix

        out["stereoDownmix"] = capo_medialive.types.eac3_stereo_downmix._serialize_json(
            value["stereo_downmix"]
        )
    if "surround_ex_mode" in value:
        import capo_medialive.types.eac3_surround_ex_mode

        out["surroundExMode"] = (
            capo_medialive.types.eac3_surround_ex_mode._serialize_json(
                value["surround_ex_mode"]
            )
        )
    if "surround_mode" in value:
        import capo_medialive.types.eac3_surround_mode

        out["surroundMode"] = capo_medialive.types.eac3_surround_mode._serialize_json(
            value["surround_mode"]
        )
    return out


def _deserialize_json(data: dict) -> Eac3Settings:
    out: Eac3Settings = {}  # type: ignore[typeddict-item]
    if data.get("attenuationControl") is not None:
        import capo_medialive.types.eac3_attenuation_control

        out["attenuation_control"] = (
            capo_medialive.types.eac3_attenuation_control._deserialize_json(
                data["attenuationControl"]
            )
        )
    if data.get("bitrate") is not None:
        out["bitrate"] = float(data["bitrate"])
    if data.get("bitstreamMode") is not None:
        import capo_medialive.types.eac3_bitstream_mode

        out["bitstream_mode"] = (
            capo_medialive.types.eac3_bitstream_mode._deserialize_json(
                data["bitstreamMode"]
            )
        )
    if data.get("codingMode") is not None:
        import capo_medialive.types.eac3_coding_mode

        out["coding_mode"] = capo_medialive.types.eac3_coding_mode._deserialize_json(
            data["codingMode"]
        )
    if data.get("dcFilter") is not None:
        import capo_medialive.types.eac3_dc_filter

        out["dc_filter"] = capo_medialive.types.eac3_dc_filter._deserialize_json(
            data["dcFilter"]
        )
    if data.get("dialnorm") is not None:
        out["dialnorm"] = data["dialnorm"]
    if data.get("drcLine") is not None:
        import capo_medialive.types.eac3_drc_line

        out["drc_line"] = capo_medialive.types.eac3_drc_line._deserialize_json(
            data["drcLine"]
        )
    if data.get("drcRf") is not None:
        import capo_medialive.types.eac3_drc_rf

        out["drc_rf"] = capo_medialive.types.eac3_drc_rf._deserialize_json(
            data["drcRf"]
        )
    if data.get("lfeControl") is not None:
        import capo_medialive.types.eac3_lfe_control

        out["lfe_control"] = capo_medialive.types.eac3_lfe_control._deserialize_json(
            data["lfeControl"]
        )
    if data.get("lfeFilter") is not None:
        import capo_medialive.types.eac3_lfe_filter

        out["lfe_filter"] = capo_medialive.types.eac3_lfe_filter._deserialize_json(
            data["lfeFilter"]
        )
    if data.get("loRoCenterMixLevel") is not None:
        out["lo_ro_center_mix_level"] = float(data["loRoCenterMixLevel"])
    if data.get("loRoSurroundMixLevel") is not None:
        out["lo_ro_surround_mix_level"] = float(data["loRoSurroundMixLevel"])
    if data.get("ltRtCenterMixLevel") is not None:
        out["lt_rt_center_mix_level"] = float(data["ltRtCenterMixLevel"])
    if data.get("ltRtSurroundMixLevel") is not None:
        out["lt_rt_surround_mix_level"] = float(data["ltRtSurroundMixLevel"])
    if data.get("metadataControl") is not None:
        import capo_medialive.types.eac3_metadata_control

        out["metadata_control"] = (
            capo_medialive.types.eac3_metadata_control._deserialize_json(
                data["metadataControl"]
            )
        )
    if data.get("passthroughControl") is not None:
        import capo_medialive.types.eac3_passthrough_control

        out["passthrough_control"] = (
            capo_medialive.types.eac3_passthrough_control._deserialize_json(
                data["passthroughControl"]
            )
        )
    if data.get("phaseControl") is not None:
        import capo_medialive.types.eac3_phase_control

        out["phase_control"] = (
            capo_medialive.types.eac3_phase_control._deserialize_json(
                data["phaseControl"]
            )
        )
    if data.get("stereoDownmix") is not None:
        import capo_medialive.types.eac3_stereo_downmix

        out["stereo_downmix"] = (
            capo_medialive.types.eac3_stereo_downmix._deserialize_json(
                data["stereoDownmix"]
            )
        )
    if data.get("surroundExMode") is not None:
        import capo_medialive.types.eac3_surround_ex_mode

        out["surround_ex_mode"] = (
            capo_medialive.types.eac3_surround_ex_mode._deserialize_json(
                data["surroundExMode"]
            )
        )
    if data.get("surroundMode") is not None:
        import capo_medialive.types.eac3_surround_mode

        out["surround_mode"] = (
            capo_medialive.types.eac3_surround_mode._deserialize_json(
                data["surroundMode"]
            )
        )
    return out
