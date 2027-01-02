"""Generated from Smithy shape ``com.amazonaws.supplychain#CreateInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_supplychain.errors import DeserializationError

if TYPE_CHECKING:
    import capo_supplychain.types.instance


class CreateInstanceResponse(TypedDict, closed=True):
    instance: "capo_supplychain.types.instance.Instance"
    """<p>The AWS Supply Chain instance resource data details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateInstanceResponse:
    out: CreateInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("instance") is not None:
        import capo_supplychain.types.instance

        out["instance"] = capo_supplychain.types.instance._deserialize_json(
            data["instance"]
        )
    else:
        raise DeserializationError("CreateInstanceResponse.instance required")
    return out
