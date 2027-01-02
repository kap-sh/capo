"""Generated from Smithy shape ``com.amazonaws.resiliencehub#DescribeAppResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_resiliencehub.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehub.types.app


class DescribeAppResponse(TypedDict, closed=True):
    app: "capo_resiliencehub.types.app.App"
    """<p>The specified application, returned as an object with details including compliance status, creation time, description, resiliency score, and more.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAppResponse:
    out: DescribeAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("app") is not None:
        import capo_resiliencehub.types.app

        out["app"] = capo_resiliencehub.types.app._deserialize_json(data["app"])
    else:
        raise DeserializationError("DescribeAppResponse.app required")
    return out


def _redact_sensitive(value: DescribeAppResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "app" in value:
        import capo_resiliencehub.types.app

        out["app"] = capo_resiliencehub.types.app._redact_sensitive(value["app"])
    return out
