"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapmirrorPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy


class UpdateSnapmirrorPolicyResponse(TypedDict, closed=True):
    snapmirror_policy: NotRequired["capo_fsx.types.snapmirror_policy.SnapmirrorPolicy"]
    """<p>A description of the SnapMirror policy that was just updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateSnapmirrorPolicyResponse:
    out: UpdateSnapmirrorPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorPolicy") is not None:
        import capo_fsx.types.snapmirror_policy

        out["snapmirror_policy"] = (
            capo_fsx.types.snapmirror_policy._deserialize_aws_json_1_1(
                data["SnapmirrorPolicy"]
            )
        )
    return out
