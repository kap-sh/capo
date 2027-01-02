"""Generated from Smithy shape ``com.amazonaws.workdocs#ResourcePath``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.resource_path_component_list


class ResourcePath(TypedDict, closed=True):
    components: NotRequired[
        "capo_workdocs.types.resource_path_component_list.ResourcePathComponentList"
    ]
    """<p>The components of the resource path.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourcePath:
    out: ResourcePath = {}  # type: ignore[typeddict-item]
    if data.get("Components") is not None:
        import capo_workdocs.types.resource_path_component_list

        out["components"] = (
            capo_workdocs.types.resource_path_component_list._deserialize_json(
                data["Components"]
            )
        )
    return out


def _redact_sensitive(value: ResourcePath) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "components" in value:
        import capo_workdocs.types.resource_path_component_list

        out["components"] = (
            capo_workdocs.types.resource_path_component_list._redact_sensitive(
                value["components"]
            )
        )
    return out
