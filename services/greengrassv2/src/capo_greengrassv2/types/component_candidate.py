"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentCandidate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.component_name_string
    import capo_greengrassv2.types.component_version_requirement_map
    import capo_greengrassv2.types.component_version_string


class ComponentCandidate(TypedDict, closed=True):
    component_name: NotRequired[
        "capo_greengrassv2.types.component_name_string.ComponentNameString"
    ]
    """<p>The name of the component.</p>"""
    component_version: NotRequired[
        "capo_greengrassv2.types.component_version_string.ComponentVersionString"
    ]
    """<p>The version of the component.</p>"""
    version_requirements: NotRequired[
        "capo_greengrassv2.types.component_version_requirement_map.ComponentVersionRequirementMap"
    ]
    """<p>The version requirements for the component's dependencies. Greengrass core devices get the version requirements from component recipes.</p> <p>IoT Greengrass V2 uses semantic version constraints. For more information, see <a href="https://semver.org/">Semantic Versioning</a>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentCandidate) -> dict:
    out: dict = {}
    if "component_name" in value:
        out["componentName"] = value["component_name"]
    if "component_version" in value:
        out["componentVersion"] = value["component_version"]
    if "version_requirements" in value:
        import capo_greengrassv2.types.component_version_requirement_map

        out["versionRequirements"] = (
            capo_greengrassv2.types.component_version_requirement_map._serialize_json(
                value["version_requirements"]
            )
        )
    return out
