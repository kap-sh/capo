"""Generated from Smithy shape ``com.amazonaws.s3tables#ListStorageLensConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.next_token


class ListStorageLensConfigurationsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_s3tables.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> from a previous response, to get the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListStorageLensConfigurationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListStorageLensConfigurationsRequest:
    out: ListStorageLensConfigurationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
