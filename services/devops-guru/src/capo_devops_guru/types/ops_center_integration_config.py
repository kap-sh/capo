"""Generated from Smithy shape ``com.amazonaws.devopsguru#OpsCenterIntegrationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.opt_in_status


class OpsCenterIntegrationConfig(TypedDict, closed=True):
    opt_in_status: NotRequired["capo_devops_guru.types.opt_in_status.OptInStatus"]
    """<p> Specifies if DevOps Guru is enabled to create an Amazon Web Services Systems Manager OpsItem for each created insight. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OpsCenterIntegrationConfig) -> dict:
    out: dict = {}
    if "opt_in_status" in value:
        import capo_devops_guru.types.opt_in_status

        out["OptInStatus"] = capo_devops_guru.types.opt_in_status._serialize_json(
            value["opt_in_status"]
        )
    return out
