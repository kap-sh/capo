"""Generated from Smithy shape ``com.amazonaws.rds#CreateBranchResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.branch


class CreateBranchResult(TypedDict, closed=True):
    branch: NotRequired["capo_rds.types.branch.Branch"]


# --- awsQuery ser/de ---
def serialize_query(
    value: CreateBranchResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "branch" in value:
        import capo_rds.types.branch

        capo_rds.types.branch.serialize_query(
            value["branch"], pairs, f"{key_prefix}Branch"
        )


def deserialize_query(el: Element) -> CreateBranchResult:
    out: CreateBranchResult = {}  # type: ignore[typeddict-item]
    child_branch = el.find("Branch")
    if child_branch is not None:
        import capo_rds.types.branch

        out["branch"] = capo_rds.types.branch.deserialize_query(child_branch)
    return out
