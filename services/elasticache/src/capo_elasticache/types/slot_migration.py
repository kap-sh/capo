"""Generated from Smithy shape ``com.amazonaws.elasticache#SlotMigration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.double


class SlotMigration(TypedDict, closed=True):
    progress_percentage: NotRequired["capo_elasticache.types.double.Double"]
    """<p>The percentage of the slot migration that is complete.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SlotMigration:
    out: SlotMigration = {}  # type: ignore[typeddict-item]
    child_progress_percentage = el.find("ProgressPercentage")
    if child_progress_percentage is not None:
        out["progress_percentage"] = float(child_progress_percentage.text or "")
    return out
