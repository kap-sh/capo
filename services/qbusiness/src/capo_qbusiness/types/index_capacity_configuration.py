"""Generated from Smithy shape ``com.amazonaws.qbusiness#IndexCapacityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.index_capacity_integer


class IndexCapacityConfiguration(TypedDict, closed=True):
    units: NotRequired[
        "capo_qbusiness.types.index_capacity_integer.IndexCapacityInteger"
    ]
    """<p>The number of storage units configured for an Amazon Q Business index.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IndexCapacityConfiguration) -> dict:
    out: dict = {}
    if "units" in value:
        out["units"] = value["units"]
    return out


def _deserialize_json(data: dict) -> IndexCapacityConfiguration:
    out: IndexCapacityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("units") is not None:
        out["units"] = data["units"]
    return out
