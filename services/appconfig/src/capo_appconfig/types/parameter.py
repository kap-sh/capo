"""Generated from Smithy shape ``com.amazonaws.appconfig#Parameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.boolean
    import capo_appconfig.types.description


class Parameter(TypedDict, closed=True):
    description: NotRequired["capo_appconfig.types.description.Description"]
    """<p>Information about the parameter.</p>"""
    required: "capo_appconfig.types.boolean.Boolean"
    """<p>A parameter value must be specified in the extension association.</p>"""
    dynamic: "capo_appconfig.types.boolean.Boolean"
    """<p>Indicates whether this parameter's value can be supplied at the extension's action point instead of during extension association. Dynamic parameters can't be marked <code>Required</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Parameter) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    out["Required"] = value.get("required", False)
    out["Dynamic"] = value.get("dynamic", False)
    return out


def _deserialize_json(data: dict) -> Parameter:
    out: Parameter = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Required") is not None:
        out["required"] = data["Required"]
    else:
        out["required"] = False
    if data.get("Dynamic") is not None:
        out["dynamic"] = data["Dynamic"]
    else:
        out["dynamic"] = False
    return out
