"""Generated from Smithy shape ``com.amazonaws.amplify#UpdateAppResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_amplify.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplify.types.app


class UpdateAppResult(TypedDict, closed=True):
    app: "capo_amplify.types.app.App"
    """<p>Represents the updated Amplify app. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAppResult:
    out: UpdateAppResult = {}  # type: ignore[typeddict-item]
    if data.get("app") is not None:
        import capo_amplify.types.app

        out["app"] = capo_amplify.types.app._deserialize_json(data["app"])
    else:
        raise DeserializationError("UpdateAppResult.app required")
    return out


def _redact_sensitive(value: UpdateAppResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "app" in value:
        import capo_amplify.types.app

        out["app"] = capo_amplify.types.app._redact_sensitive(value["app"])
    return out
