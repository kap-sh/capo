"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateProtectedQueryOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_query


class UpdateProtectedQueryOutput(TypedDict, closed=True):
    protected_query: "capo_cleanrooms.types.protected_query.ProtectedQuery"
    """<p>The protected query output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateProtectedQueryOutput:
    out: UpdateProtectedQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("protectedQuery") is not None:
        import capo_cleanrooms.types.protected_query

        out["protected_query"] = (
            capo_cleanrooms.types.protected_query._deserialize_json(
                data["protectedQuery"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateProtectedQueryOutput.protected_query required"
        )
    return out


def _redact_sensitive(value: UpdateProtectedQueryOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "protected_query" in value:
        import capo_cleanrooms.types.protected_query

        out["protected_query"] = (
            capo_cleanrooms.types.protected_query._redact_sensitive(
                value["protected_query"]
            )
        )
    return out
