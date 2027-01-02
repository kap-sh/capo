"""Generated from Smithy shape ``com.amazonaws.networkmanager#Relationship``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string

Relationship = TypedDict(
    "Relationship",
    {
        "from": NotRequired[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ],
        "to": NotRequired[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Relationship:
    out: Relationship = {}  # type: ignore[typeddict-item]
    if data.get("From") is not None:
        out["from"] = data["From"]
    if data.get("To") is not None:
        out["to"] = data["To"]
    return out
