"""Generated from Smithy shape ``com.amazonaws.redshift#AuthorizeSnapshotAccessResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.snapshot


class AuthorizeSnapshotAccessResult(TypedDict, closed=True):
    snapshot: NotRequired["capo_redshift.types.snapshot.Snapshot"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AuthorizeSnapshotAccessResult:
    out: AuthorizeSnapshotAccessResult = {}  # type: ignore[typeddict-item]
    child_snapshot = el.find("Snapshot")
    if child_snapshot is not None:
        import capo_redshift.types.snapshot

        out["snapshot"] = capo_redshift.types.snapshot._deserialize_query(
            child_snapshot
        )
    return out
