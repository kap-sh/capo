"""Generated from Smithy shape ``com.amazonaws.qconnect#AssistantIntegrationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.generic_arn


class AssistantIntegrationConfiguration(TypedDict, closed=True):
    topic_integration_arn: NotRequired["capo_qconnect.types.generic_arn.GenericArn"]
    """<p>The Amazon Resource Name (ARN) of the integrated Amazon SNS topic used for streaming chat messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssistantIntegrationConfiguration:
    out: AssistantIntegrationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("topicIntegrationArn") is not None:
        out["topic_integration_arn"] = data["topicIntegrationArn"]
    return out
