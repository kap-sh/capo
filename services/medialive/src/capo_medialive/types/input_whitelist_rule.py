"""Generated from Smithy shape ``com.amazonaws.medialive#InputWhitelistRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputWhitelistRule(TypedDict, closed=True):
    cidr: NotRequired["capo_medialive.types.__string.__string"]
    """The IPv4 CIDR that's whitelisted."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputWhitelistRule:
    out: InputWhitelistRule = {}  # type: ignore[typeddict-item]
    if data.get("cidr") is not None:
        out["cidr"] = data["cidr"]
    return out
