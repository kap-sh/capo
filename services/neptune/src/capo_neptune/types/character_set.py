"""Generated from Smithy shape ``com.amazonaws.neptune#CharacterSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string


class CharacterSet(TypedDict, closed=True):
    character_set_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the character set.</p>"""
    character_set_description: NotRequired["capo_neptune.types.string.String"]
    """<p>The description of the character set.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CharacterSet:
    out: CharacterSet = {}  # type: ignore[typeddict-item]
    child_character_set_name = el.find("CharacterSetName")
    if child_character_set_name is not None:
        out["character_set_name"] = str(child_character_set_name.text or "")
    child_character_set_description = el.find("CharacterSetDescription")
    if child_character_set_description is not None:
        out["character_set_description"] = str(
            child_character_set_description.text or ""
        )
    return out
