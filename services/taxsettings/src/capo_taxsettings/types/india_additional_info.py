"""Generated from Smithy shape ``com.amazonaws.taxsettings#IndiaAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.pan


class IndiaAdditionalInfo(TypedDict, closed=True):
    pan: NotRequired["capo_taxsettings.types.pan.Pan"]
    """<p> India pan information associated with the account. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IndiaAdditionalInfo:
    out: IndiaAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("pan") is not None:
        out["pan"] = data["pan"]
    return out
