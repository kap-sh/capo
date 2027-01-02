"""Generated from Smithy shape ``com.amazonaws.inspector2#ListConnectorsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.connector_list
    import capo_inspector2.types.connector_next_token


class ListConnectorsResponse(TypedDict, closed=True):
    items: "capo_inspector2.types.connector_list.ConnectorList"
    """<p>A list of connectors.</p>"""
    next_token: NotRequired[
        "capo_inspector2.types.connector_next_token.ConnectorNextToken"
    ]
    """<p>A pagination token. If this value is not null, there are additional results available. Use this token in the <code>nextToken</code> parameter of a subsequent request to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorsResponse:
    out: ListConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_inspector2.types.connector_list

        out["items"] = capo_inspector2.types.connector_list._deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListConnectorsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "next_token" in value:
        out["next_token"] = "*** Sensitive Data Redacted ***"
    return out
