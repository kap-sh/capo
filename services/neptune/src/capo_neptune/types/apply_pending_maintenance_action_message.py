"""Generated from Smithy shape ``com.amazonaws.neptune#ApplyPendingMaintenanceActionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string


class ApplyPendingMaintenanceActionMessage(TypedDict, closed=True):
    resource_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource that the pending maintenance action applies to. For information about creating an ARN, see <a href="https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing"> Constructing an Amazon Resource Name (ARN)</a>.</p>"""
    apply_action: NotRequired["capo_neptune.types.string.String"]
    """<p>The pending maintenance action to apply to this resource.</p> <p>Valid values: <code>system-update</code>, <code>db-upgrade</code> </p>"""
    opt_in_type: NotRequired["capo_neptune.types.string.String"]
    """<p>A value that specifies the type of opt-in request, or undoes an opt-in request. An opt-in request of type <code>immediate</code> can't be undone.</p> <p>Valid values:</p> <ul> <li> <p> <code>immediate</code> - Apply the maintenance action immediately.</p> </li> <li> <p> <code>next-maintenance</code> - Apply the maintenance action during the next maintenance window for the resource.</p> </li> <li> <p> <code>undo-opt-in</code> - Cancel any existing <code>next-maintenance</code> opt-in requests.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ApplyPendingMaintenanceActionMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_identifier" in value:
        pairs.append(
            (f"{key_prefix}ResourceIdentifier", str(value["resource_identifier"]))
        )
    if "apply_action" in value:
        pairs.append((f"{key_prefix}ApplyAction", str(value["apply_action"])))
    if "opt_in_type" in value:
        pairs.append((f"{key_prefix}OptInType", str(value["opt_in_type"])))
