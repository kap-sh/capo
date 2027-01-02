"""Generated from Smithy shape ``com.amazonaws.rds#CreateBranchResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.branch


class CreateBranchResult(TypedDict, closed=True):
    branch: NotRequired["capo_rds.types.branch.Branch"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateBranchResult:
    out: CreateBranchResult = {}  # type: ignore[typeddict-item]
    child_branch = el.find("Branch")
    if child_branch is not None:
        import capo_rds.types.branch

        out["branch"] = capo_rds.types.branch._deserialize_query(child_branch)
    return out
