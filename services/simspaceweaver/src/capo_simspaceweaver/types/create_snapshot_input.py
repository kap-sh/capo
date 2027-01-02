"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#CreateSnapshotInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.s3_destination
    import capo_simspaceweaver.types.sim_space_weaver_resource_name


class CreateSnapshotInput(TypedDict, closed=True):
    simulation: "capo_simspaceweaver.types.sim_space_weaver_resource_name.SimSpaceWeaverResourceName"
    """<p>The name of the simulation.</p>"""
    destination: "capo_simspaceweaver.types.s3_destination.S3Destination"
    """<p>The Amazon S3 bucket and optional folder (object key prefix) where SimSpace Weaver creates the snapshot file.</p> <p>The Amazon S3 bucket must be in the same Amazon Web Services Region as the simulation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSnapshotInput) -> dict:
    out: dict = {}
    out["Simulation"] = value["simulation"]
    import capo_simspaceweaver.types.s3_destination

    out["Destination"] = capo_simspaceweaver.types.s3_destination._serialize_json(
        value["destination"]
    )
    return out
