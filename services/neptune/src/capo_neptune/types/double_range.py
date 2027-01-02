"""Generated from Smithy shape ``com.amazonaws.neptune#DoubleRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.double

DoubleRange = TypedDict(
    "DoubleRange",
    {
        "from": NotRequired["capo_neptune.types.double.Double"],
        "to": NotRequired["capo_neptune.types.double.Double"],
    },
    closed=True,
)


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DoubleRange:
    out: DoubleRange = {}  # type: ignore[typeddict-item]
    child_from = el.find("From")
    if child_from is not None:
        out["from"] = float(child_from.text or "")
    child_to = el.find("To")
    if child_to is not None:
        out["to"] = float(child_to.text or "")
    return out
