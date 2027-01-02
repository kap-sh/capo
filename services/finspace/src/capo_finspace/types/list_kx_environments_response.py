"""Generated from Smithy shape ``com.amazonaws.finspace#ListKxEnvironmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_environment_list
    import capo_finspace.types.pagination_token


class ListKxEnvironmentsResponse(TypedDict, closed=True):
    environments: NotRequired[
        "capo_finspace.types.kx_environment_list.KxEnvironmentList"
    ]
    """<p>A list of environments in an account.</p>"""
    next_token: NotRequired["capo_finspace.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKxEnvironmentsResponse:
    out: ListKxEnvironmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("environments") is not None:
        import capo_finspace.types.kx_environment_list

        out["environments"] = capo_finspace.types.kx_environment_list._deserialize_json(
            data["environments"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
