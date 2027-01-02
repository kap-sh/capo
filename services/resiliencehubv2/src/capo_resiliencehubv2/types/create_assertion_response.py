"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateAssertionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.assertion


class CreateAssertionResponse(TypedDict, closed=True):
    assertion: "capo_resiliencehubv2.types.assertion.Assertion"
    """<p>The created assertion.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAssertionResponse:
    out: CreateAssertionResponse = {}  # type: ignore[typeddict-item]
    if data.get("assertion") is not None:
        import capo_resiliencehubv2.types.assertion

        out["assertion"] = capo_resiliencehubv2.types.assertion._deserialize_json(
            data["assertion"]
        )
    else:
        raise DeserializationError("CreateAssertionResponse.assertion required")
    return out
