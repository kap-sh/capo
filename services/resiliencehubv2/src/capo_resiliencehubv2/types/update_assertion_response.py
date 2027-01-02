"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UpdateAssertionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.assertion


class UpdateAssertionResponse(TypedDict, closed=True):
    assertion: "capo_resiliencehubv2.types.assertion.Assertion"
    """<p>The updated assertion.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAssertionResponse:
    out: UpdateAssertionResponse = {}  # type: ignore[typeddict-item]
    if data.get("assertion") is not None:
        import capo_resiliencehubv2.types.assertion

        out["assertion"] = capo_resiliencehubv2.types.assertion._deserialize_json(
            data["assertion"]
        )
    else:
        raise DeserializationError("UpdateAssertionResponse.assertion required")
    return out
