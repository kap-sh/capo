"""Generated from Smithy shape ``com.amazonaws.datazone#AssetOwnershipTransfer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.asset_ownership_transfer_status
    import capo_datazone.types.project_id


class AssetOwnershipTransfer(TypedDict, closed=True):
    status: "capo_datazone.types.asset_ownership_transfer_status.AssetOwnershipTransferStatus"
    """<p>The status of the ownership transfer. Valid values:</p> <ul> <li> <p> <code>IN_PROGRESS</code> — The transfer is in progress. Requests that change the asset or its listing fail until the transfer completes.</p> </li> <li> <p> <code>SUCCEEDED</code> — The transfer completed. The target project owns the asset, its listing, and the subscriptions to the asset.</p> </li> <li> <p> <code>FAILED</code> — The transfer didn't complete, and the service rolled back its changes. The source project owns the asset.</p> </li> </ul>"""
    source_project_id: "capo_datazone.types.project_id.ProjectId"
    """<p>The ID of the project that owned the asset when the transfer started.</p>"""
    target_project_id: "capo_datazone.types.project_id.ProjectId"
    """<p>The ID of the project that the asset is transferred to.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the transfer started.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the status of the transfer was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssetOwnershipTransfer) -> dict:
    out: dict = {}
    import capo_datazone.types.asset_ownership_transfer_status

    out["status"] = capo_datazone.types.asset_ownership_transfer_status.serialize_json(
        value["status"]
    )
    out["sourceProjectId"] = value["source_project_id"]
    out["targetProjectId"] = value["target_project_id"]
    if "started_at" in value:
        import capo_datazone.types._prelude.timestamp

        out["startedAt"] = capo_datazone.types._prelude.timestamp.serialize_json(
            value["started_at"]
        )
    if "updated_at" in value:
        import capo_datazone.types._prelude.timestamp

        out["updatedAt"] = capo_datazone.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> AssetOwnershipTransfer:
    out: AssetOwnershipTransfer = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_datazone.types.asset_ownership_transfer_status

        out["status"] = (
            capo_datazone.types.asset_ownership_transfer_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_datazone.types.asset_ownership_transfer_status.AssetOwnershipTransferStatus",
            "",
        )
    if data.get("sourceProjectId") is not None:
        out["source_project_id"] = data["sourceProjectId"]
    else:
        out["source_project_id"] = ""
    if data.get("targetProjectId") is not None:
        out["target_project_id"] = data["targetProjectId"]
    else:
        out["target_project_id"] = ""
    if data.get("startedAt") is not None:
        import capo_datazone.types._prelude.timestamp

        out["started_at"] = capo_datazone.types._prelude.timestamp.deserialize_json(
            data["startedAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_datazone.types._prelude.timestamp

        out["updated_at"] = capo_datazone.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    return out
