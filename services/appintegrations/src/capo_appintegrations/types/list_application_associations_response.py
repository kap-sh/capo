"""Generated from Smithy shape ``com.amazonaws.appintegrations#ListApplicationAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.application_associations_list
    import capo_appintegrations.types.next_token


class ListApplicationAssociationsResponse(TypedDict, closed=True):
    application_associations: NotRequired[
        "capo_appintegrations.types.application_associations_list.ApplicationAssociationsList"
    ]
    """<p>List of Application Associations for the Application.</p>"""
    next_token: NotRequired["capo_appintegrations.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationAssociationsResponse:
    out: ListApplicationAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationAssociations") is not None:
        import capo_appintegrations.types.application_associations_list

        out["application_associations"] = (
            capo_appintegrations.types.application_associations_list._deserialize_json(
                data["ApplicationAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
