"""Generated from Smithy shape ``com.amazonaws.macie2#ListClassificationScopesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_classification_scope_summary
    import capo_macie2.types.next_token


class ListClassificationScopesResponse(TypedDict, closed=True):
    classification_scopes: NotRequired[
        "capo_macie2.types.__list_of_classification_scope_summary.__listOfClassificationScopeSummary"
    ]
    """<p>An array that specifies the unique identifier and name of the classification scope for the account.</p>"""
    next_token: NotRequired["capo_macie2.types.next_token.NextToken"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListClassificationScopesResponse:
    out: ListClassificationScopesResponse = {}  # type: ignore[typeddict-item]
    if data.get("classificationScopes") is not None:
        import capo_macie2.types.__list_of_classification_scope_summary

        out["classification_scopes"] = (
            capo_macie2.types.__list_of_classification_scope_summary._deserialize_json(
                data["classificationScopes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
