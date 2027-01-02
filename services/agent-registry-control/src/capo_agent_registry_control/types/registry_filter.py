"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.filter_values
    import capo_agent_registry_control.types.registry_filter_name


class RegistryFilter(TypedDict, closed=True):
    name: "capo_agent_registry_control.types.registry_filter_name.RegistryFilterName"
    """<p>The attribute to filter on</p>"""
    values: "capo_agent_registry_control.types.filter_values.FilterValues"
    """<p>The values to match for the attribute</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryFilter) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.registry_filter_name

    out["name"] = (
        capo_agent_registry_control.types.registry_filter_name._serialize_json(
            value["name"]
        )
    )
    import capo_agent_registry_control.types.filter_values

    out["values"] = capo_agent_registry_control.types.filter_values._serialize_json(
        value["values"]
    )
    return out
