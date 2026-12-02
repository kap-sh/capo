"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.connection_item_id
    import capo_assurance.types.connection_item_kind
    import capo_assurance.types.connection_item_name
    import capo_assurance.types.connection_item_url


class ConnectionItem(TypedDict, closed=True):
    id: "capo_assurance.types.connection_item_id.ConnectionItemId"
    """<p>The identifier of the item. To list the contents of the item, pass this value as <code>parentId</code>. This doesn't apply to a <code>FILE</code>.</p>"""
    kind: "capo_assurance.types.connection_item_kind.ConnectionItemKind"
    """<p>The type of item. Valid values:</p> <ul> <li> <p> <code>FILE</code> – A document that you can link as evidence.</p> </li> <li> <p> <code>FOLDER</code> – A folder that contains other items.</p> </li> <li> <p> <code>LIBRARY</code> – A SharePoint document library.</p> </li> <li> <p> <code>REPOSITORY</code> – A GitHub repository.</p> </li> <li> <p> <code>SITE</code> – A SharePoint site.</p> </li> </ul>"""
    name: "capo_assurance.types.connection_item_name.ConnectionItemName"
    """<p>The display name of the item.</p>"""
    url: NotRequired["capo_assurance.types.connection_item_url.ConnectionItemUrl"]
    """<p>The URL of the item. This field is present for a <code>FILE</code>. To add the file as evidence, pass this value as <code>reference</code> to <code>PutEvidence</code>.</p>"""
    size_bytes: NotRequired["int"]
    """<p>The size of the item in bytes. This field is present for a <code>FILE</code>.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time when the provider last recorded a change to the item. This field is present for a <code>FILE</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionItem) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_assurance.types.connection_item_kind

    out["kind"] = capo_assurance.types.connection_item_kind.serialize_cbor(
        value["kind"]
    )
    out["name"] = value["name"]
    if "url" in value:
        out["url"] = value["url"]
    if "size_bytes" in value:
        out["sizeBytes"] = value["size_bytes"]
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    return out


def deserialize_cbor(data: dict) -> ConnectionItem:
    out: ConnectionItem = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("kind") is not None:
        import capo_assurance.types.connection_item_kind

        out["kind"] = capo_assurance.types.connection_item_kind.deserialize_cbor(
            data["kind"]
        )
    else:
        import typing

        out["kind"] = typing.cast(
            "capo_assurance.types.connection_item_kind.ConnectionItemKind", ""
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("sizeBytes") is not None:
        out["size_bytes"] = data["sizeBytes"]
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    return out


def redact_sensitive(value: ConnectionItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "id" in value:
        out["id"] = "*** Sensitive Data Redacted ***"
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "url" in value:
        out["url"] = "*** Sensitive Data Redacted ***"
    return out
