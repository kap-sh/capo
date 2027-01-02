"""Generated from Smithy shape ``com.amazonaws.supplychain#UpdateInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_supplychain.errors import DeserializationError

if TYPE_CHECKING:
    import capo_supplychain.types.instance


class UpdateInstanceResponse(TypedDict, closed=True):
    instance: "capo_supplychain.types.instance.Instance"
    """<p>The instance resource data details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateInstanceResponse:
    out: UpdateInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("instance") is not None:
        import capo_supplychain.types.instance

        out["instance"] = capo_supplychain.types.instance._deserialize_json(
            data["instance"]
        )
    else:
        raise DeserializationError("UpdateInstanceResponse.instance required")
    return out
