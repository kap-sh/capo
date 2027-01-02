"""Generated from Smithy shape ``com.amazonaws.ec2#CancelConversionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.conversion_task_id
    import capo_ec2.types.string


class CancelConversionRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    conversion_task_id: NotRequired[
        "capo_ec2.types.conversion_task_id.ConversionTaskId"
    ]
    """<p>The ID of the conversion task.</p>"""
    reason_message: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for canceling the conversion task.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CancelConversionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "conversion_task_id" in value:
        pairs.append(
            (f"{key_prefix}ConversionTaskId", str(value["conversion_task_id"]))
        )
    if "reason_message" in value:
        pairs.append((f"{key_prefix}ReasonMessage", str(value["reason_message"])))
