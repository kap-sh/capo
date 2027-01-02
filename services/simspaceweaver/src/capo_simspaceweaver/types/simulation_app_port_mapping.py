"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#SimulationAppPortMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.port_number


class SimulationAppPortMapping(TypedDict, closed=True):
    declared: NotRequired["capo_simspaceweaver.types.port_number.PortNumber"]
    """<p>The TCP/UDP port number of the app, declared in the simulation schema. SimSpace Weaver maps the <code>Declared</code> port to the <code>Actual</code> port. The source code for the app should bind to the <code>Declared</code> port.</p>"""
    actual: NotRequired["capo_simspaceweaver.types.port_number.PortNumber"]
    """<p>The TCP/UDP port number of the running app. SimSpace Weaver dynamically assigns this port number when the app starts. SimSpace Weaver maps the <code>Declared</code> port to the <code>Actual</code> port. Clients connect to the app using the app's IP address and the <code>Actual</code> port number.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SimulationAppPortMapping:
    out: SimulationAppPortMapping = {}  # type: ignore[typeddict-item]
    if data.get("Declared") is not None:
        out["declared"] = data["Declared"]
    if data.get("Actual") is not None:
        out["actual"] = data["Actual"]
    return out
