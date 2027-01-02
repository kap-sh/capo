"""Generated from Smithy shape ``com.amazonaws.pcs#UpdateQueueSlurmConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.slurm_custom_settings


class UpdateQueueSlurmConfigurationRequest(TypedDict, closed=True):
    slurm_custom_settings: NotRequired[
        "capo_pcs.types.slurm_custom_settings.SlurmCustomSettings"
    ]
    """<p>Additional Slurm-specific configuration that directly maps to Slurm settings.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateQueueSlurmConfigurationRequest) -> dict:
    out: dict = {}
    if "slurm_custom_settings" in value:
        import capo_pcs.types.slurm_custom_settings

        out["slurmCustomSettings"] = (
            capo_pcs.types.slurm_custom_settings._serialize_aws_json_1_0(
                value["slurm_custom_settings"]
            )
        )
    return out
