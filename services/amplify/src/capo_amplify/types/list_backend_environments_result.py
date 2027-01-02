"""Generated from Smithy shape ``com.amazonaws.amplify#ListBackendEnvironmentsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.backend_environments
    import capo_amplify.types.next_token


class ListBackendEnvironmentsResult(TypedDict, closed=True):
    backend_environments: "capo_amplify.types.backend_environments.BackendEnvironments"
    """<p>The list of backend environments for an Amplify app. </p>"""
    next_token: NotRequired["capo_amplify.types.next_token.NextToken"]
    """<p>A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBackendEnvironmentsResult:
    out: ListBackendEnvironmentsResult = {}  # type: ignore[typeddict-item]
    if data.get("backendEnvironments") is not None:
        import capo_amplify.types.backend_environments

        out["backend_environments"] = (
            capo_amplify.types.backend_environments._deserialize_json(
                data["backendEnvironments"]
            )
        )
    else:
        out["backend_environments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
