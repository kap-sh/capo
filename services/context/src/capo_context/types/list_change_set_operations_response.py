"""Generated from Smithy shape ``com.amazonaws.context#ListChangeSetOperationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.change_set_operation_list
    import capo_context.types.pagination_token


class ListChangeSetOperationsResponse(TypedDict, closed=True):
    items: "capo_context.types.change_set_operation_list.ChangeSetOperationList"
    """<p>This page of the change set's operations.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Pagination cursor for the next page. Absent when no more operations remain.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListChangeSetOperationsResponse) -> dict:
    out: dict = {}
    import capo_context.types.change_set_operation_list

    out["items"] = capo_context.types.change_set_operation_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListChangeSetOperationsResponse:
    out: ListChangeSetOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.change_set_operation_list

        out["items"] = capo_context.types.change_set_operation_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListChangeSetOperationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_context.types.change_set_operation_list

        out["items"] = capo_context.types.change_set_operation_list.redact_sensitive(
            value["items"]
        )
    return out
