"""Generated from Smithy shape ``com.amazonaws.neptune#Timezone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string


class Timezone(TypedDict, closed=True):
    timezone_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the time zone.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Timezone:
    out: Timezone = {}  # type: ignore[typeddict-item]
    child_timezone_name = el.find("TimezoneName")
    if child_timezone_name is not None:
        out["timezone_name"] = str(child_timezone_name.text or "")
    return out
