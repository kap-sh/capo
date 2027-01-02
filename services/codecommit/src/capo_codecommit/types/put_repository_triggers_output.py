"""Generated from Smithy shape ``com.amazonaws.codecommit#PutRepositoryTriggersOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_triggers_configuration_id


class PutRepositoryTriggersOutput(TypedDict, closed=True):
    configuration_id: NotRequired[
        "capo_codecommit.types.repository_triggers_configuration_id.RepositoryTriggersConfigurationId"
    ]
    """<p>The system-generated unique ID for the create or update operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRepositoryTriggersOutput:
    out: PutRepositoryTriggersOutput = {}  # type: ignore[typeddict-item]
    if data.get("configurationId") is not None:
        out["configuration_id"] = data["configurationId"]
    return out
