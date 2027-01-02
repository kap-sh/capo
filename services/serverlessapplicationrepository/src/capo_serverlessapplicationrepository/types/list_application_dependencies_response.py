"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#ListApplicationDependenciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.__list_of_application_dependency_summary
    import capo_serverlessapplicationrepository.types.__string


class ListApplicationDependenciesResponse(TypedDict, closed=True):
    dependencies: NotRequired[
        "capo_serverlessapplicationrepository.types.__list_of_application_dependency_summary.__listOfApplicationDependencySummary"
    ]
    """<p>An array of application summaries nested in the application.</p>"""
    next_token: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The token to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationDependenciesResponse:
    out: ListApplicationDependenciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("dependencies") is not None:
        import capo_serverlessapplicationrepository.types.__list_of_application_dependency_summary

        out["dependencies"] = (
            capo_serverlessapplicationrepository.types.__list_of_application_dependency_summary._deserialize_json(
                data["dependencies"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
