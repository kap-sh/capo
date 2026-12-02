"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateCloneConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.clone_split_action


class UpdateCloneConfiguration(TypedDict, closed=True):
    split_action: NotRequired["capo_fsx.types.clone_split_action.CloneSplitAction"]
    """<p>Set to <code>START</code> to split the clone from its parent volume. Splitting copies the data that the clone shares with the parent volume, so that the clone becomes an independent volume that no longer depends on the parent. After the split, the volume uses storage for all of its data.</p> <p>When you split a clone, keep the following in mind:</p> <ul> <li> <p> <code>SplitAction</code> must be the only property that you change in the <code>UpdateVolume</code> request.</p> </li> <li> <p>You can't split a data protection (<code>DP</code>) clone.</p> </li> <li> <p>The split fails if the clone has locked snapshots, such as snapshots that a SnapMirror relationship uses or that a retention period protects, or if a backup of the clone is in progress. To allow the split, Amazon FSx deletes the snapshots that it created for backups of the clone, so the next backup transfers more data. Amazon FSx doesn't delete snapshots that you created.</p> </li> </ul> <p>The split runs in the background. To monitor its progress, use the <code>VOLUME_CLONE_SPLIT</code> administrative action in the volume's <code>AdministrativeActions</code>. When the split completes, the volume no longer has a <code>CloneConfiguration</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateCloneConfiguration) -> dict:
    out: dict = {}
    if "split_action" in value:
        import capo_fsx.types.clone_split_action

        out["SplitAction"] = capo_fsx.types.clone_split_action.serialize_aws_json_1_1(
            value["split_action"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateCloneConfiguration:
    out: UpdateCloneConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SplitAction") is not None:
        import capo_fsx.types.clone_split_action

        out["split_action"] = (
            capo_fsx.types.clone_split_action.deserialize_aws_json_1_1(
                data["SplitAction"]
            )
        )
    return out
