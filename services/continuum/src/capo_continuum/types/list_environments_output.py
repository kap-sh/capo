"""Generated from Smithy shape ``com.amazonaws.continuum#ListEnvironmentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_list_entries
    import capo_continuum.types.next_token


class ListEnvironmentsOutput(TypedDict, closed=True):
    items: "capo_continuum.types.environment_list_entries.EnvironmentListEntries"
    """<p>The items.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """A pagination token to retrieve the next page of results. Absent when there are no more results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEnvironmentsOutput:
    out: ListEnvironmentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_continuum.types.environment_list_entries

        out["items"] = capo_continuum.types.environment_list_entries._deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
