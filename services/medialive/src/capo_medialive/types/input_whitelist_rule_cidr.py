"""Generated from Smithy shape ``com.amazonaws.medialive#InputWhitelistRuleCidr``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputWhitelistRuleCidr(TypedDict, closed=True):
    cidr: NotRequired["capo_medialive.types.__string.__string"]
    """The IPv4 CIDR to whitelist."""


# --- restJson1 ser/de ---
def _serialize_json(value: InputWhitelistRuleCidr) -> dict:
    out: dict = {}
    if "cidr" in value:
        out["cidr"] = value["cidr"]
    return out
