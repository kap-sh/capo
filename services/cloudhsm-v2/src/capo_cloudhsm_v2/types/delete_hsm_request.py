"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#DeleteHsmRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.cluster_id
    import capo_cloudhsm_v2.types.eni_id
    import capo_cloudhsm_v2.types.hsm_id
    import capo_cloudhsm_v2.types.ip_address


class DeleteHsmRequest(TypedDict, closed=True):
    cluster_id: "capo_cloudhsm_v2.types.cluster_id.ClusterId"
    """<p>The identifier (ID) of the cluster that contains the HSM that you are deleting.</p>"""
    hsm_id: NotRequired["capo_cloudhsm_v2.types.hsm_id.HsmId"]
    """<p>The identifier (ID) of the HSM that you are deleting.</p>"""
    eni_id: NotRequired["capo_cloudhsm_v2.types.eni_id.EniId"]
    """<p>The identifier (ID) of the elastic network interface (ENI) of the HSM that you are deleting.</p>"""
    eni_ip: NotRequired["capo_cloudhsm_v2.types.ip_address.IpAddress"]
    """<p>The IP address of the elastic network interface (ENI) of the HSM that you are deleting.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteHsmRequest) -> dict:
    out: dict = {}
    out["ClusterId"] = value["cluster_id"]
    if "hsm_id" in value:
        out["HsmId"] = value["hsm_id"]
    if "eni_id" in value:
        out["EniId"] = value["eni_id"]
    if "eni_ip" in value:
        out["EniIp"] = value["eni_ip"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteHsmRequest) -> dict:
    out: dict = {}
    out["ClusterId"] = value["cluster_id"]
    if "hsm_id" in value:
        out["HsmId"] = value["hsm_id"]
    if "eni_id" in value:
        out["EniId"] = value["eni_id"]
    if "eni_ip" in value:
        out["EniIp"] = value["eni_ip"]
    return out
