"""Generated from Smithy shape ``com.amazonaws.glacier#VaultLockPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.string


class VaultLockPolicy(TypedDict, closed=True):
    policy: NotRequired["capo_glacier.types.string.string"]
    """<p>The vault lock policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VaultLockPolicy) -> dict:
    out: dict = {}
    if "policy" in value:
        out["Policy"] = value["policy"]
    return out
