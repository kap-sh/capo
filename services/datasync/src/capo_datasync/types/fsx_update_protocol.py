"""Generated from Smithy shape ``com.amazonaws.datasync#FsxUpdateProtocol``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.fsx_protocol_nfs
    import capo_datasync.types.fsx_update_protocol_smb


class FsxUpdateProtocol(TypedDict, closed=True):
    nfs: NotRequired["capo_datasync.types.fsx_protocol_nfs.FsxProtocolNfs"]
    smb: NotRequired["capo_datasync.types.fsx_update_protocol_smb.FsxUpdateProtocolSmb"]
    """<p>Specifies the Server Message Block (SMB) protocol configuration that DataSync uses to access your FSx for ONTAP file system's storage virtual machine (SVM).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FsxUpdateProtocol) -> dict:
    out: dict = {}
    if "nfs" in value:
        import capo_datasync.types.fsx_protocol_nfs

        out["NFS"] = capo_datasync.types.fsx_protocol_nfs._serialize_aws_json_1_1(
            value["nfs"]
        )
    if "smb" in value:
        import capo_datasync.types.fsx_update_protocol_smb

        out["SMB"] = (
            capo_datasync.types.fsx_update_protocol_smb._serialize_aws_json_1_1(
                value["smb"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FsxUpdateProtocol) -> dict:
    out: dict = {}
    if "nfs" in value:
        import capo_datasync.types.fsx_protocol_nfs

        out["NFS"] = capo_datasync.types.fsx_protocol_nfs._serialize_cbor(value["nfs"])
    if "smb" in value:
        import capo_datasync.types.fsx_update_protocol_smb

        out["SMB"] = capo_datasync.types.fsx_update_protocol_smb._serialize_cbor(
            value["smb"]
        )
    return out


def _redact_sensitive(value: FsxUpdateProtocol) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "smb" in value:
        import capo_datasync.types.fsx_update_protocol_smb

        out["smb"] = capo_datasync.types.fsx_update_protocol_smb._redact_sensitive(
            value["smb"]
        )
    return out
