"""Generated from Smithy shape ``com.amazonaws.datazone#UpdateAssetOwnerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError

if TYPE_CHECKING:
    import capo_datazone.types.asset_id
    import capo_datazone.types.asset_ownership_transfer
    import capo_datazone.types.revision


class UpdateAssetOwnerOutput(TypedDict, closed=True):
    id: "capo_datazone.types.asset_id.AssetId"
    """<p>The ID of the asset.</p>"""
    revision: "capo_datazone.types.revision.Revision"
    """<p>The revision of the asset that was created when the transfer started.</p>"""
    ownership_transfer: (
        "capo_datazone.types.asset_ownership_transfer.AssetOwnershipTransfer"
    )
    """<p>The state of the ownership transfer that the request started.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAssetOwnerOutput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["revision"] = value["revision"]
    import capo_datazone.types.asset_ownership_transfer

    out["ownershipTransfer"] = (
        capo_datazone.types.asset_ownership_transfer.serialize_json(
            value["ownership_transfer"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateAssetOwnerOutput:
    out: UpdateAssetOwnerOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = ""
    if data.get("ownershipTransfer") is not None:
        import capo_datazone.types.asset_ownership_transfer

        out["ownership_transfer"] = (
            capo_datazone.types.asset_ownership_transfer.deserialize_json(
                data["ownershipTransfer"]
            )
        )
    else:
        raise DeserializationError("UpdateAssetOwnerOutput.ownership_transfer required")
    return out
