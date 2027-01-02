"""Generated from Smithy shape ``com.amazonaws.mediaconvert#EsamSignalProcessingNotification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string_pattern_sn_signal_processing_notification_ns


class EsamSignalProcessingNotification(TypedDict, closed=True):
    scc_xml: NotRequired[
        "capo_mediaconvert.types.__string_pattern_sn_signal_processing_notification_ns.__stringPatternSNSignalProcessingNotificationNS"
    ]
    """Provide your ESAM SignalProcessingNotification XML document inside your JSON job settings. Form the XML document as per OC-SP-ESAM-API-I03-131025. The transcoder will use the signal processing instructions in the message that you supply. For your MPEG2-TS file outputs, if you want the service to place SCTE-35 markers at the insertion points you specify in the XML document, you must also enable SCTE-35 ESAM. Note that you can either specify an ESAM XML document or enable SCTE-35 passthrough. You can't do both."""


# --- restJson1 ser/de ---
def _serialize_json(value: EsamSignalProcessingNotification) -> dict:
    out: dict = {}
    if "scc_xml" in value:
        out["sccXml"] = value["scc_xml"]
    return out


def _deserialize_json(data: dict) -> EsamSignalProcessingNotification:
    out: EsamSignalProcessingNotification = {}  # type: ignore[typeddict-item]
    if data.get("sccXml") is not None:
        out["scc_xml"] = data["sccXml"]
    return out
