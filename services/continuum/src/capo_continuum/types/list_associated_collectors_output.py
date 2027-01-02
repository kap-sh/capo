"""Generated from Smithy shape ``com.amazonaws.continuum#ListAssociatedCollectorsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.associated_collectors
    import capo_continuum.types.next_token


class ListAssociatedCollectorsOutput(TypedDict, closed=True):
    associated_collectors: (
        "capo_continuum.types.associated_collectors.AssociatedCollectors"
    )
    """<p>The associated Collectors.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """Pagination token for the next page, if present."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssociatedCollectorsOutput:
    out: ListAssociatedCollectorsOutput = {}  # type: ignore[typeddict-item]
    if data.get("associatedCollectors") is not None:
        import capo_continuum.types.associated_collectors

        out["associated_collectors"] = (
            capo_continuum.types.associated_collectors._deserialize_json(
                data["associatedCollectors"]
            )
        )
    else:
        out["associated_collectors"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
