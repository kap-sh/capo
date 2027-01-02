"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Reference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.data_set_reference


class Reference(TypedDict, closed=True):
    dataset: NotRequired["capo_iotsitewise.types.data_set_reference.DataSetReference"]
    """<p>Contains the dataset reference information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Reference:
    out: Reference = {}  # type: ignore[typeddict-item]
    if data.get("dataset") is not None:
        import capo_iotsitewise.types.data_set_reference

        out["dataset"] = capo_iotsitewise.types.data_set_reference._deserialize_json(
            data["dataset"]
        )
    return out
