"""Generated from Smithy shape ``com.amazonaws.pcs#SlurmRestRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.slurm_rest_mode


class SlurmRestRequest(TypedDict, closed=True):
    mode: "capo_pcs.types.slurm_rest_mode.SlurmRestMode"
    """<p>The default value for <code>mode</code> is <code>NONE</code>. A value of <code>STANDARD</code> means the Slurm REST API is enabled.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SlurmRestRequest) -> dict:
    out: dict = {}
    import capo_pcs.types.slurm_rest_mode

    out["mode"] = capo_pcs.types.slurm_rest_mode._serialize_aws_json_1_0(value["mode"])
    return out
