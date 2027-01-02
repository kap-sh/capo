"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexProgramPacketIdentifiersMap``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__list_of__integer


class MultiplexProgramPacketIdentifiersMap(TypedDict, closed=True):
    audio_pids: NotRequired["capo_medialive.types.__list_of__integer.__listOf__integer"]
    dvb_sub_pids: NotRequired[
        "capo_medialive.types.__list_of__integer.__listOf__integer"
    ]
    dvb_teletext_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    etv_platform_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    etv_signal_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    klv_data_pids: NotRequired[
        "capo_medialive.types.__list_of__integer.__listOf__integer"
    ]
    pcr_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    pmt_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    private_metadata_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    scte27_pids: NotRequired[
        "capo_medialive.types.__list_of__integer.__listOf__integer"
    ]
    scte35_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    timed_metadata_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    video_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    arib_captions_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    dvb_teletext_pids: NotRequired[
        "capo_medialive.types.__list_of__integer.__listOf__integer"
    ]
    ecm_pid: NotRequired["capo_medialive.types.__integer.__integer"]
    smpte2038_pid: NotRequired["capo_medialive.types.__integer.__integer"]


# --- restJson1 ser/de ---
def _serialize_json(value: MultiplexProgramPacketIdentifiersMap) -> dict:
    out: dict = {}
    if "audio_pids" in value:
        import capo_medialive.types.__list_of__integer

        out["audioPids"] = capo_medialive.types.__list_of__integer._serialize_json(
            value["audio_pids"]
        )
    if "dvb_sub_pids" in value:
        import capo_medialive.types.__list_of__integer

        out["dvbSubPids"] = capo_medialive.types.__list_of__integer._serialize_json(
            value["dvb_sub_pids"]
        )
    if "dvb_teletext_pid" in value:
        out["dvbTeletextPid"] = value["dvb_teletext_pid"]
    if "etv_platform_pid" in value:
        out["etvPlatformPid"] = value["etv_platform_pid"]
    if "etv_signal_pid" in value:
        out["etvSignalPid"] = value["etv_signal_pid"]
    if "klv_data_pids" in value:
        import capo_medialive.types.__list_of__integer

        out["klvDataPids"] = capo_medialive.types.__list_of__integer._serialize_json(
            value["klv_data_pids"]
        )
    if "pcr_pid" in value:
        out["pcrPid"] = value["pcr_pid"]
    if "pmt_pid" in value:
        out["pmtPid"] = value["pmt_pid"]
    if "private_metadata_pid" in value:
        out["privateMetadataPid"] = value["private_metadata_pid"]
    if "scte27_pids" in value:
        import capo_medialive.types.__list_of__integer

        out["scte27Pids"] = capo_medialive.types.__list_of__integer._serialize_json(
            value["scte27_pids"]
        )
    if "scte35_pid" in value:
        out["scte35Pid"] = value["scte35_pid"]
    if "timed_metadata_pid" in value:
        out["timedMetadataPid"] = value["timed_metadata_pid"]
    if "video_pid" in value:
        out["videoPid"] = value["video_pid"]
    if "arib_captions_pid" in value:
        out["aribCaptionsPid"] = value["arib_captions_pid"]
    if "dvb_teletext_pids" in value:
        import capo_medialive.types.__list_of__integer

        out["dvbTeletextPids"] = (
            capo_medialive.types.__list_of__integer._serialize_json(
                value["dvb_teletext_pids"]
            )
        )
    if "ecm_pid" in value:
        out["ecmPid"] = value["ecm_pid"]
    if "smpte2038_pid" in value:
        out["smpte2038Pid"] = value["smpte2038_pid"]
    return out


def _deserialize_json(data: dict) -> MultiplexProgramPacketIdentifiersMap:
    out: MultiplexProgramPacketIdentifiersMap = {}  # type: ignore[typeddict-item]
    if data.get("audioPids") is not None:
        import capo_medialive.types.__list_of__integer

        out["audio_pids"] = capo_medialive.types.__list_of__integer._deserialize_json(
            data["audioPids"]
        )
    if data.get("dvbSubPids") is not None:
        import capo_medialive.types.__list_of__integer

        out["dvb_sub_pids"] = capo_medialive.types.__list_of__integer._deserialize_json(
            data["dvbSubPids"]
        )
    if data.get("dvbTeletextPid") is not None:
        out["dvb_teletext_pid"] = data["dvbTeletextPid"]
    if data.get("etvPlatformPid") is not None:
        out["etv_platform_pid"] = data["etvPlatformPid"]
    if data.get("etvSignalPid") is not None:
        out["etv_signal_pid"] = data["etvSignalPid"]
    if data.get("klvDataPids") is not None:
        import capo_medialive.types.__list_of__integer

        out["klv_data_pids"] = (
            capo_medialive.types.__list_of__integer._deserialize_json(
                data["klvDataPids"]
            )
        )
    if data.get("pcrPid") is not None:
        out["pcr_pid"] = data["pcrPid"]
    if data.get("pmtPid") is not None:
        out["pmt_pid"] = data["pmtPid"]
    if data.get("privateMetadataPid") is not None:
        out["private_metadata_pid"] = data["privateMetadataPid"]
    if data.get("scte27Pids") is not None:
        import capo_medialive.types.__list_of__integer

        out["scte27_pids"] = capo_medialive.types.__list_of__integer._deserialize_json(
            data["scte27Pids"]
        )
    if data.get("scte35Pid") is not None:
        out["scte35_pid"] = data["scte35Pid"]
    if data.get("timedMetadataPid") is not None:
        out["timed_metadata_pid"] = data["timedMetadataPid"]
    if data.get("videoPid") is not None:
        out["video_pid"] = data["videoPid"]
    if data.get("aribCaptionsPid") is not None:
        out["arib_captions_pid"] = data["aribCaptionsPid"]
    if data.get("dvbTeletextPids") is not None:
        import capo_medialive.types.__list_of__integer

        out["dvb_teletext_pids"] = (
            capo_medialive.types.__list_of__integer._deserialize_json(
                data["dvbTeletextPids"]
            )
        )
    if data.get("ecmPid") is not None:
        out["ecm_pid"] = data["ecmPid"]
    if data.get("smpte2038Pid") is not None:
        out["smpte2038_pid"] = data["smpte2038Pid"]
    return out
