"""Generated from Smithy shape ``com.amazonaws.codecommit#GetBranchOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.branch_info


class GetBranchOutput(TypedDict, closed=True):
    branch: NotRequired["capo_codecommit.types.branch_info.BranchInfo"]
    """<p>The name of the branch.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBranchOutput:
    out: GetBranchOutput = {}  # type: ignore[typeddict-item]
    if data.get("branch") is not None:
        import capo_codecommit.types.branch_info

        out["branch"] = capo_codecommit.types.branch_info._deserialize_aws_json_1_1(
            data["branch"]
        )
    return out
