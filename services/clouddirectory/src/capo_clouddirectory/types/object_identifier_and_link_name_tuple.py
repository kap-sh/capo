"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ObjectIdentifierAndLinkNameTuple``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.link_name
    import capo_clouddirectory.types.object_identifier


class ObjectIdentifierAndLinkNameTuple(TypedDict, closed=True):
    object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The ID that is associated with the object.</p>"""
    link_name: NotRequired["capo_clouddirectory.types.link_name.LinkName"]
    """<p>The name of the link between the parent and the child object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ObjectIdentifierAndLinkNameTuple:
    out: ObjectIdentifierAndLinkNameTuple = {}  # type: ignore[typeddict-item]
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    if data.get("LinkName") is not None:
        out["link_name"] = data["LinkName"]
    return out
