"""Generated from Smithy shape ``com.amazonaws.finspace#PortRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.port

PortRange = TypedDict(
    "PortRange",
    {
        "from": "capo_finspace.types.port.Port",
        "to": "capo_finspace.types.port.Port",
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _serialize_json(value: PortRange) -> dict:
    out: dict = {}
    out["from"] = value.get("from", 0)
    out["to"] = value.get("to", 0)
    return out


def _deserialize_json(data: dict) -> PortRange:
    out: PortRange = {}  # type: ignore[typeddict-item]
    if data.get("from") is not None:
        out["from"] = data["from"]
    else:
        out["from"] = 0
    if data.get("to") is not None:
        out["to"] = data["to"]
    else:
        out["to"] = 0
    return out
