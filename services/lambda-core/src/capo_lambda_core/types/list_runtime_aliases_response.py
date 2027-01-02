"""Generated from Smithy shape ``com.amazonaws.lambdacore#ListRuntimeAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda_core.types.runtime_alias_list


class ListRuntimeAliasesResponse(TypedDict, closed=True):
    items: "capo_lambda_core.types.runtime_alias_list.RuntimeAliasList"
    """The list of runtime aliases for the current page of results."""
    next_token: NotRequired["str"]
    """The pagination token to include in a subsequent request to retrieve the next page of results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRuntimeAliasesResponse:
    out: ListRuntimeAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_lambda_core.types.runtime_alias_list

        out["items"] = capo_lambda_core.types.runtime_alias_list._deserialize_json(
            data["Items"]
        )
    else:
        out["items"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
