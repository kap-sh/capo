"""Generated from Smithy shape ``com.amazonaws.assurance#ListConnectionItemsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.connection_item_list
    import capo_assurance.types.pagination_token


class ListConnectionItemsOutput(TypedDict, closed=True):
    items: "capo_assurance.types.connection_item_list.ConnectionItemList"
    """<p>The items at the requested level.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The token to pass to get the next page of results. Absent on the last page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListConnectionItemsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.connection_item_list

    out["items"] = capo_assurance.types.connection_item_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListConnectionItemsOutput:
    out: ListConnectionItemsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_assurance.types.connection_item_list

        out["items"] = capo_assurance.types.connection_item_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListConnectionItemsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_assurance.types.connection_item_list

        out["items"] = capo_assurance.types.connection_item_list.redact_sensitive(
            value["items"]
        )
    return out
