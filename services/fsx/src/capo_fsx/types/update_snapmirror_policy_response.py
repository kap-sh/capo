"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapmirrorPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy


class UpdateSnapmirrorPolicyResponse(TypedDict, closed=True):
    snapmirror_policy: NotRequired["capo_fsx.types.snapmirror_policy.SnapmirrorPolicy"]
    """<p>A description of the SnapMirror policy that was just updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSnapmirrorPolicyResponse) -> dict:
    out: dict = {}
    if "snapmirror_policy" in value:
        import capo_fsx.types.snapmirror_policy

        out["SnapmirrorPolicy"] = (
            capo_fsx.types.snapmirror_policy.serialize_aws_json_1_1(
                value["snapmirror_policy"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSnapmirrorPolicyResponse:
    out: UpdateSnapmirrorPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorPolicy") is not None:
        import capo_fsx.types.snapmirror_policy

        out["snapmirror_policy"] = (
            capo_fsx.types.snapmirror_policy.deserialize_aws_json_1_1(
                data["SnapmirrorPolicy"]
            )
        )
    return out
