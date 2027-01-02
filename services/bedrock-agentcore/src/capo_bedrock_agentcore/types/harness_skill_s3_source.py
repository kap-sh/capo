"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessSkillS3Source``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_skill_s3_uri


class HarnessSkillS3Source(TypedDict, closed=True):
    uri: "capo_bedrock_agentcore.types.harness_skill_s3_uri.HarnessSkillS3Uri"
    """<p>The S3 URI pointing to the skill directory (e.g., s3://bucket/skills/my-skill/).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessSkillS3Source) -> dict:
    out: dict = {}
    out["uri"] = value["uri"]
    return out
