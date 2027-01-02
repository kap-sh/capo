"""Generated from Smithy shape ``com.amazonaws.macie2#IpCity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class IpCity(TypedDict, closed=True):
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the city.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IpCity:
    out: IpCity = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
