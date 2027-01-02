"""Generated from Smithy shape ``com.amazonaws.location#LteLocalId``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.earfcn
    import capo_location.types.pci


class LteLocalId(TypedDict, closed=True):
    earfcn: "capo_location.types.earfcn.Earfcn"
    """<p>E-UTRA (Evolved Universal Terrestrial Radio Access) absolute radio frequency channel number (EARFCN).</p>"""
    pci: "capo_location.types.pci.Pci"
    """<p>Physical Cell ID (PCI).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LteLocalId) -> dict:
    out: dict = {}
    out["Earfcn"] = value.get("earfcn", 0)
    out["Pci"] = value.get("pci", 0)
    return out
