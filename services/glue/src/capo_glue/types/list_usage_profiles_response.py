"""Generated from Smithy shape ``com.amazonaws.glue#ListUsageProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.orchestration_token
    import capo_glue.types.usage_profile_definition_list


class ListUsageProfilesResponse(TypedDict, closed=True):
    profiles: NotRequired[
        "capo_glue.types.usage_profile_definition_list.UsageProfileDefinitionList"
    ]
    """<p>A list of usage profile (<code>UsageProfileDefinition</code>) objects.</p>"""
    next_token: NotRequired["capo_glue.types.orchestration_token.OrchestrationToken"]
    """<p>A continuation token, present if the current list segment is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListUsageProfilesResponse:
    out: ListUsageProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Profiles") is not None:
        import capo_glue.types.usage_profile_definition_list

        out["profiles"] = (
            capo_glue.types.usage_profile_definition_list._deserialize_aws_json_1_1(
                data["Profiles"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
