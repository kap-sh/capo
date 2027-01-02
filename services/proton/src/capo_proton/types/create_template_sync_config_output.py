"""Generated from Smithy shape ``com.amazonaws.proton#CreateTemplateSyncConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.template_sync_config


class CreateTemplateSyncConfigOutput(TypedDict, closed=True):
    template_sync_config: NotRequired[
        "capo_proton.types.template_sync_config.TemplateSyncConfig"
    ]
    """<p>The template sync configuration detail data that's returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateTemplateSyncConfigOutput:
    out: CreateTemplateSyncConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("templateSyncConfig") is not None:
        import capo_proton.types.template_sync_config

        out["template_sync_config"] = (
            capo_proton.types.template_sync_config._deserialize_aws_json_1_0(
                data["templateSyncConfig"]
            )
        )
    return out
