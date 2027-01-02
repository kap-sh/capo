"""Generated from Smithy shape ``com.amazonaws.fsx#CreateVolumeFromBackupResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.volume


class CreateVolumeFromBackupResponse(TypedDict, closed=True):
    volume: NotRequired["capo_fsx.types.volume.Volume"]
    """<p>Returned after a successful <code>CreateVolumeFromBackup</code> API operation, describing the volume just created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateVolumeFromBackupResponse:
    out: CreateVolumeFromBackupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Volume") is not None:
        import capo_fsx.types.volume

        out["volume"] = capo_fsx.types.volume._deserialize_aws_json_1_1(data["Volume"])
    return out


def _redact_sensitive(value: CreateVolumeFromBackupResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "volume" in value:
        import capo_fsx.types.volume

        out["volume"] = capo_fsx.types.volume._redact_sensitive(value["volume"])
    return out
