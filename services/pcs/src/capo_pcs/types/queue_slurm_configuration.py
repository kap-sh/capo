"""Generated from Smithy shape ``com.amazonaws.pcs#QueueSlurmConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.slurm_custom_settings


class QueueSlurmConfiguration(TypedDict, closed=True):
    slurm_custom_settings: NotRequired[
        "capo_pcs.types.slurm_custom_settings.SlurmCustomSettings"
    ]
    """<p>Additional Slurm-specific configuration that directly maps to Slurm settings.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> QueueSlurmConfiguration:
    out: QueueSlurmConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("slurmCustomSettings") is not None:
        import capo_pcs.types.slurm_custom_settings

        out["slurm_custom_settings"] = (
            capo_pcs.types.slurm_custom_settings._deserialize_aws_json_1_0(
                data["slurmCustomSettings"]
            )
        )
    return out
