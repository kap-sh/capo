"""Generated from Smithy shape ``com.amazonaws.codecommit#GetPullRequestOverrideStateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.arn
    import capo_codecommit.types.overridden


class GetPullRequestOverrideStateOutput(TypedDict, closed=True):
    overridden: "capo_codecommit.types.overridden.Overridden"
    """<p>A Boolean value that indicates whether a pull request has had its rules set aside (TRUE) or whether all approval rules still apply (FALSE).</p>"""
    overrider: NotRequired["capo_codecommit.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for the pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPullRequestOverrideStateOutput:
    out: GetPullRequestOverrideStateOutput = {}  # type: ignore[typeddict-item]
    if data.get("overridden") is not None:
        out["overridden"] = data["overridden"]
    else:
        out["overridden"] = False
    if data.get("overrider") is not None:
        out["overrider"] = data["overrider"]
    return out
