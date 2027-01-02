"""Generated from Smithy shape ``com.amazonaws.memorydb#DeleteSnapshotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.snapshot


class DeleteSnapshotResponse(TypedDict, closed=True):
    snapshot: NotRequired["capo_memorydb.types.snapshot.Snapshot"]
    """<p>The snapshot object that has been deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteSnapshotResponse:
    out: DeleteSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("Snapshot") is not None:
        import capo_memorydb.types.snapshot

        out["snapshot"] = capo_memorydb.types.snapshot._deserialize_aws_json_1_1(
            data["Snapshot"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteSnapshotResponse:
    out: DeleteSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("Snapshot") is not None:
        import capo_memorydb.types.snapshot

        out["snapshot"] = capo_memorydb.types.snapshot._deserialize_cbor(
            data["Snapshot"]
        )
    return out
