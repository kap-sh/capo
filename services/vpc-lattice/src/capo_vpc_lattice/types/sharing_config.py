"""Generated from Smithy shape ``com.amazonaws.vpclattice#SharingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.boolean


class SharingConfig(TypedDict, closed=True):
    enabled: NotRequired["capo_vpc_lattice.types.boolean.Boolean"]
    """<p>Specifies if the service network is enabled for sharing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SharingConfig) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> SharingConfig:
    out: SharingConfig = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
