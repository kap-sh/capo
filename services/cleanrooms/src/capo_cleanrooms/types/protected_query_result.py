"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedQueryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_query_output


class ProtectedQueryResult(TypedDict, closed=True):
    output: "capo_cleanrooms.types.protected_query_output.ProtectedQueryOutput"
    """<p>The output of the protected query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedQueryResult:
    out: ProtectedQueryResult = {}  # type: ignore[typeddict-item]
    if data.get("output") is not None:
        import capo_cleanrooms.types.protected_query_output

        out["output"] = capo_cleanrooms.types.protected_query_output._deserialize_json(
            data["output"]
        )
    else:
        out["output"] = {"$unknown": {"name": ""}}
    return out
