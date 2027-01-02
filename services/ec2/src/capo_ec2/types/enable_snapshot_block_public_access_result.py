"""Generated from Smithy shape ``com.amazonaws.ec2#EnableSnapshotBlockPublicAccessResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.snapshot_block_public_access_state


class EnableSnapshotBlockPublicAccessResult(TypedDict, closed=True):
    state: NotRequired[
        "capo_ec2.types.snapshot_block_public_access_state.SnapshotBlockPublicAccessState"
    ]
    """<p>The state of block public access for snapshots for the account and Region. Returns either <code>block-all-sharing</code> or <code>block-new-sharing</code> if the request succeeds.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EnableSnapshotBlockPublicAccessResult:
    out: EnableSnapshotBlockPublicAccessResult = {}  # type: ignore[typeddict-item]
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.snapshot_block_public_access_state

        out["state"] = (
            capo_ec2.types.snapshot_block_public_access_state._deserialize_ec2_query(
                child_state
            )
        )
    return out
