"""Generated from Smithy shape ``com.amazonaws.codecommit#GetRepositoryTriggersOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_triggers_configuration_id
    import capo_codecommit.types.repository_triggers_list


class GetRepositoryTriggersOutput(TypedDict, closed=True):
    configuration_id: NotRequired[
        "capo_codecommit.types.repository_triggers_configuration_id.RepositoryTriggersConfigurationId"
    ]
    """<p>The system-generated unique ID for the trigger.</p>"""
    triggers: NotRequired[
        "capo_codecommit.types.repository_triggers_list.RepositoryTriggersList"
    ]
    """<p>The JSON block of configuration information for each trigger.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRepositoryTriggersOutput:
    out: GetRepositoryTriggersOutput = {}  # type: ignore[typeddict-item]
    if data.get("configurationId") is not None:
        out["configuration_id"] = data["configurationId"]
    if data.get("triggers") is not None:
        import capo_codecommit.types.repository_triggers_list

        out["triggers"] = (
            capo_codecommit.types.repository_triggers_list._deserialize_aws_json_1_1(
                data["triggers"]
            )
        )
    return out
