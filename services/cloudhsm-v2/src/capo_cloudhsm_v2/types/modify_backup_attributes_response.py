"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#ModifyBackupAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.backup


class ModifyBackupAttributesResponse(TypedDict, closed=True):
    backup: NotRequired["capo_cloudhsm_v2.types.backup.Backup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModifyBackupAttributesResponse:
    out: ModifyBackupAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Backup") is not None:
        import capo_cloudhsm_v2.types.backup

        out["backup"] = capo_cloudhsm_v2.types.backup._deserialize_aws_json_1_1(
            data["Backup"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ModifyBackupAttributesResponse:
    out: ModifyBackupAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Backup") is not None:
        import capo_cloudhsm_v2.types.backup

        out["backup"] = capo_cloudhsm_v2.types.backup._deserialize_cbor(data["Backup"])
    return out
