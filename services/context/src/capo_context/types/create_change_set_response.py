"""Generated from Smithy shape ``com.amazonaws.context#CreateChangeSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_control
    import capo_context.types.change_set_id
    import capo_context.types.change_set_status


class CreateChangeSetResponse(TypedDict, closed=True):
    status: "capo_context.types.change_set_status.ChangeSetStatus"
    """<p>PENDING (held for curator review) or PUBLISHED (applied). A replay reports the change set's current one.</p>"""
    access_control: NotRequired["capo_context.types.access_control.AccessControl"]
    """<p>See <code>AccessControl</code>. The service returns it on every response.</p> <p>Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's <code>title</code> names no nodes or edges.</p> </li> <li> <p> <code>NO_ACL</code> - Every caller can read the content.</p> </li> </ul>"""
    id: "capo_context.types.change_set_id.ChangeSetId"
    """<p>The ID of the change set, which AWS Context assigns. The create is idempotent on <code>clientToken</code>: a retry with the same token returns the same change set. Treat this ID as opaque, and don't assume any relationship to <code>clientToken</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateChangeSetResponse) -> dict:
    out: dict = {}
    import capo_context.types.change_set_status

    out["status"] = capo_context.types.change_set_status.serialize_cbor(value["status"])
    if "access_control" in value:
        import capo_context.types.access_control

        out["accessControl"] = capo_context.types.access_control.serialize_cbor(
            value["access_control"]
        )
    out["id"] = value["id"]
    return out


def deserialize_cbor(data: dict) -> CreateChangeSetResponse:
    out: CreateChangeSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_context.types.change_set_status

        out["status"] = capo_context.types.change_set_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.change_set_status.ChangeSetStatus", ""
        )
    if data.get("accessControl") is not None:
        import capo_context.types.access_control

        out["access_control"] = capo_context.types.access_control.deserialize_cbor(
            data["accessControl"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
