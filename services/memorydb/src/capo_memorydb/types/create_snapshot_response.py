"""Generated from Smithy shape ``com.amazonaws.memorydb#CreateSnapshotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.snapshot


class CreateSnapshotResponse(TypedDict, closed=True):
    snapshot: NotRequired["capo_memorydb.types.snapshot.Snapshot"]
    """<p>The newly-created snapshot.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSnapshotResponse:
    out: CreateSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("Snapshot") is not None:
        import capo_memorydb.types.snapshot

        out["snapshot"] = capo_memorydb.types.snapshot._deserialize_aws_json_1_1(
            data["Snapshot"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateSnapshotResponse:
    out: CreateSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("Snapshot") is not None:
        import capo_memorydb.types.snapshot

        out["snapshot"] = capo_memorydb.types.snapshot._deserialize_cbor(
            data["Snapshot"]
        )
    return out
