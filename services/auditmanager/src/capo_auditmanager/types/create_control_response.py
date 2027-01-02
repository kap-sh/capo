"""Generated from Smithy shape ``com.amazonaws.auditmanager#CreateControlResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.control


class CreateControlResponse(TypedDict, closed=True):
    control: NotRequired["capo_auditmanager.types.control.Control"]
    """<p> The new control that the <code>CreateControl</code> API returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateControlResponse:
    out: CreateControlResponse = {}  # type: ignore[typeddict-item]
    if data.get("control") is not None:
        import capo_auditmanager.types.control

        out["control"] = capo_auditmanager.types.control._deserialize_json(
            data["control"]
        )
    return out


def _redact_sensitive(value: CreateControlResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "control" in value:
        import capo_auditmanager.types.control

        out["control"] = capo_auditmanager.types.control._redact_sensitive(
            value["control"]
        )
    return out
