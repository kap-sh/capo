"""Generated from Smithy shape ``com.amazonaws.macie2#IpCountry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class IpCountry(TypedDict, closed=True):
    code: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The two-character code, in ISO 3166-1 alpha-2 format, for the country that the IP address originated from. For example, US for the United States.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the country that the IP address originated from.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IpCountry:
    out: IpCountry = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
