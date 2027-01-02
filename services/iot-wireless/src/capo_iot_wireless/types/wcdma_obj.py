"""Generated from Smithy shape ``com.amazonaws.iotwireless#WcdmaObj``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lac
    import capo_iot_wireless.types.mcc
    import capo_iot_wireless.types.mnc
    import capo_iot_wireless.types.path_loss
    import capo_iot_wireless.types.rscp
    import capo_iot_wireless.types.utran_cid
    import capo_iot_wireless.types.wcdma_local_id
    import capo_iot_wireless.types.wcdma_nmr_list


class WcdmaObj(TypedDict, closed=True):
    mcc: "capo_iot_wireless.types.mcc.MCC"
    """<p>Mobile Country Code.</p>"""
    mnc: "capo_iot_wireless.types.mnc.MNC"
    """<p>Mobile Network Code.</p>"""
    lac: NotRequired["capo_iot_wireless.types.lac.LAC"]
    """<p>Location Area Code.</p>"""
    utran_cid: "capo_iot_wireless.types.utran_cid.UtranCid"
    """<p>UTRAN (UMTS Terrestrial Radio Access Network) Cell Global Identifier.</p>"""
    wcdma_local_id: NotRequired["capo_iot_wireless.types.wcdma_local_id.WcdmaLocalId"]
    """<p>WCDMA local ID information.</p>"""
    rscp: NotRequired["capo_iot_wireless.types.rscp.RSCP"]
    """<p>Received Signal Code Power (signal power) (dBm).</p>"""
    path_loss: NotRequired["capo_iot_wireless.types.path_loss.PathLoss"]
    """<p>Path loss, or path attenuation, is the reduction in power density of an electromagnetic wave as it propagates through space.</p>"""
    wcdma_nmr: NotRequired["capo_iot_wireless.types.wcdma_nmr_list.WcdmaNmrList"]
    """<p>WCDMA object for network measurement reports.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WcdmaObj) -> dict:
    out: dict = {}
    out["Mcc"] = value["mcc"]
    out["Mnc"] = value["mnc"]
    if "lac" in value:
        out["Lac"] = value["lac"]
    out["UtranCid"] = value["utran_cid"]
    if "wcdma_local_id" in value:
        import capo_iot_wireless.types.wcdma_local_id

        out["WcdmaLocalId"] = capo_iot_wireless.types.wcdma_local_id._serialize_json(
            value["wcdma_local_id"]
        )
    if "rscp" in value:
        out["Rscp"] = value["rscp"]
    if "path_loss" in value:
        out["PathLoss"] = value["path_loss"]
    if "wcdma_nmr" in value:
        import capo_iot_wireless.types.wcdma_nmr_list

        out["WcdmaNmr"] = capo_iot_wireless.types.wcdma_nmr_list._serialize_json(
            value["wcdma_nmr"]
        )
    return out
