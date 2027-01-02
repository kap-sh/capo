"""Generated from Smithy shape ``com.amazonaws.groundstation#ComponentVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.component_type_string
    import capo_groundstation.types.version_string_list


class ComponentVersion(TypedDict, closed=True):
    component_type: "capo_groundstation.types.component_type_string.ComponentTypeString"
    """<p>Component type.</p>"""
    versions: "capo_groundstation.types.version_string_list.VersionStringList"
    """<p>List of versions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentVersion) -> dict:
    out: dict = {}
    out["componentType"] = value["component_type"]
    import capo_groundstation.types.version_string_list

    out["versions"] = capo_groundstation.types.version_string_list._serialize_json(
        value["versions"]
    )
    return out
