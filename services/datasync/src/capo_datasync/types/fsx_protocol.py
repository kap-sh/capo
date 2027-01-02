"""Generated from Smithy shape ``com.amazonaws.datasync#FsxProtocol``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.fsx_protocol_nfs
    import capo_datasync.types.fsx_protocol_smb


class FsxProtocol(TypedDict, closed=True):
    nfs: NotRequired["capo_datasync.types.fsx_protocol_nfs.FsxProtocolNfs"]
    """<p>Specifies the Network File System (NFS) protocol configuration that DataSync uses to access your FSx for OpenZFS file system or FSx for ONTAP file system's storage virtual machine (SVM).</p>"""
    smb: NotRequired["capo_datasync.types.fsx_protocol_smb.FsxProtocolSmb"]
    """<p>Specifies the Server Message Block (SMB) protocol configuration that DataSync uses to access your FSx for ONTAP file system's SVM.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FsxProtocol) -> dict:
    out: dict = {}
    if "nfs" in value:
        import capo_datasync.types.fsx_protocol_nfs

        out["NFS"] = capo_datasync.types.fsx_protocol_nfs._serialize_aws_json_1_1(
            value["nfs"]
        )
    if "smb" in value:
        import capo_datasync.types.fsx_protocol_smb

        out["SMB"] = capo_datasync.types.fsx_protocol_smb._serialize_aws_json_1_1(
            value["smb"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> FsxProtocol:
    out: FsxProtocol = {}  # type: ignore[typeddict-item]
    if data.get("NFS") is not None:
        import capo_datasync.types.fsx_protocol_nfs

        out["nfs"] = capo_datasync.types.fsx_protocol_nfs._deserialize_aws_json_1_1(
            data["NFS"]
        )
    if data.get("SMB") is not None:
        import capo_datasync.types.fsx_protocol_smb

        out["smb"] = capo_datasync.types.fsx_protocol_smb._deserialize_aws_json_1_1(
            data["SMB"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FsxProtocol) -> dict:
    out: dict = {}
    if "nfs" in value:
        import capo_datasync.types.fsx_protocol_nfs

        out["NFS"] = capo_datasync.types.fsx_protocol_nfs._serialize_cbor(value["nfs"])
    if "smb" in value:
        import capo_datasync.types.fsx_protocol_smb

        out["SMB"] = capo_datasync.types.fsx_protocol_smb._serialize_cbor(value["smb"])
    return out


def _deserialize_cbor(data: dict) -> FsxProtocol:
    out: FsxProtocol = {}  # type: ignore[typeddict-item]
    if data.get("NFS") is not None:
        import capo_datasync.types.fsx_protocol_nfs

        out["nfs"] = capo_datasync.types.fsx_protocol_nfs._deserialize_cbor(data["NFS"])
    if data.get("SMB") is not None:
        import capo_datasync.types.fsx_protocol_smb

        out["smb"] = capo_datasync.types.fsx_protocol_smb._deserialize_cbor(data["SMB"])
    return out


def _redact_sensitive(value: FsxProtocol) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "smb" in value:
        import capo_datasync.types.fsx_protocol_smb

        out["smb"] = capo_datasync.types.fsx_protocol_smb._redact_sensitive(
            value["smb"]
        )
    return out
