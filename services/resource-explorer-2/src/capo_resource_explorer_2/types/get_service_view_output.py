"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#GetServiceViewOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_resource_explorer_2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.service_view


class GetServiceViewOutput(TypedDict, closed=True):
    view: "capo_resource_explorer_2.types.service_view.ServiceView"
    """<p>A <code>ServiceView</code> object that contains the details and configuration of the requested service view.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceViewOutput:
    out: GetServiceViewOutput = {}  # type: ignore[typeddict-item]
    if data.get("View") is not None:
        import capo_resource_explorer_2.types.service_view

        out["view"] = capo_resource_explorer_2.types.service_view._deserialize_json(
            data["View"]
        )
    else:
        raise DeserializationError("GetServiceViewOutput.view required")
    return out


def _redact_sensitive(value: GetServiceViewOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "view" in value:
        import capo_resource_explorer_2.types.service_view

        out["view"] = capo_resource_explorer_2.types.service_view._redact_sensitive(
            value["view"]
        )
    return out
