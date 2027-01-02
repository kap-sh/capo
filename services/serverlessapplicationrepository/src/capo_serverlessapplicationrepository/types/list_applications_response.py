"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#ListApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.__list_of_application_summary
    import capo_serverlessapplicationrepository.types.__string


class ListApplicationsResponse(TypedDict, closed=True):
    applications: NotRequired[
        "capo_serverlessapplicationrepository.types.__list_of_application_summary.__listOfApplicationSummary"
    ]
    """<p>An array of application summaries.</p>"""
    next_token: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The token to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationsResponse:
    out: ListApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("applications") is not None:
        import capo_serverlessapplicationrepository.types.__list_of_application_summary

        out["applications"] = (
            capo_serverlessapplicationrepository.types.__list_of_application_summary._deserialize_json(
                data["applications"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
