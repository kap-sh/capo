"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PathToObjectIdentifiers``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier_list
    import capo_clouddirectory.types.path_string


class PathToObjectIdentifiers(TypedDict, closed=True):
    path: NotRequired["capo_clouddirectory.types.path_string.PathString"]
    """<p>The path that is used to identify the object starting from directory root.</p>"""
    object_identifiers: NotRequired[
        "capo_clouddirectory.types.object_identifier_list.ObjectIdentifierList"
    ]
    """<p>Lists <code>ObjectIdentifiers</code> starting from directory root to the object in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PathToObjectIdentifiers:
    out: PathToObjectIdentifiers = {}  # type: ignore[typeddict-item]
    if data.get("Path") is not None:
        out["path"] = data["Path"]
    if data.get("ObjectIdentifiers") is not None:
        import capo_clouddirectory.types.object_identifier_list

        out["object_identifiers"] = (
            capo_clouddirectory.types.object_identifier_list._deserialize_json(
                data["ObjectIdentifiers"]
            )
        )
    return out
