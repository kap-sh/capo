"""Generated from Smithy shape ``com.amazonaws.amplify#ListBranchesResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.branches
    import capo_amplify.types.next_token


class ListBranchesResult(TypedDict, closed=True):
    branches: "capo_amplify.types.branches.Branches"
    """<p> A list of branches for an Amplify app. </p>"""
    next_token: NotRequired["capo_amplify.types.next_token.NextToken"]
    """<p> A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBranchesResult:
    out: ListBranchesResult = {}  # type: ignore[typeddict-item]
    if data.get("branches") is not None:
        import capo_amplify.types.branches

        out["branches"] = capo_amplify.types.branches._deserialize_json(
            data["branches"]
        )
    else:
        out["branches"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListBranchesResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "branches" in value:
        import capo_amplify.types.branches

        out["branches"] = capo_amplify.types.branches._redact_sensitive(
            value["branches"]
        )
    return out
