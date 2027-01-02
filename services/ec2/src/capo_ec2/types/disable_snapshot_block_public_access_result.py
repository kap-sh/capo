"""Generated from Smithy shape ``com.amazonaws.ec2#DisableSnapshotBlockPublicAccessResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.snapshot_block_public_access_state


class DisableSnapshotBlockPublicAccessResult(TypedDict, closed=True):
    state: NotRequired[
        "capo_ec2.types.snapshot_block_public_access_state.SnapshotBlockPublicAccessState"
    ]
    """<p>Returns <code>unblocked</code> if the request succeeds.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DisableSnapshotBlockPublicAccessResult:
    out: DisableSnapshotBlockPublicAccessResult = {}  # type: ignore[typeddict-item]
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.snapshot_block_public_access_state

        out["state"] = (
            capo_ec2.types.snapshot_block_public_access_state._deserialize_ec2_query(
                child_state
            )
        )
    return out
