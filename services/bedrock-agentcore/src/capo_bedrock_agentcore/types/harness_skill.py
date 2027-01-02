"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessSkill``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_skill_aws_skills_source
    import capo_bedrock_agentcore.types.harness_skill_git_source
    import capo_bedrock_agentcore.types.harness_skill_path
    import capo_bedrock_agentcore.types.harness_skill_s3_source


class HarnessSkillPathMember(TypedDict, closed=True):
    path: "capo_bedrock_agentcore.types.harness_skill_path.HarnessSkillPath"


class HarnessSkillS3Member(TypedDict, closed=True):
    s3: "capo_bedrock_agentcore.types.harness_skill_s3_source.HarnessSkillS3Source"


class HarnessSkillGitMember(TypedDict, closed=True):
    git: "capo_bedrock_agentcore.types.harness_skill_git_source.HarnessSkillGitSource"


class HarnessSkillAwsSkillsMember(TypedDict, closed=True):
    awsSkills: "capo_bedrock_agentcore.types.harness_skill_aws_skills_source.HarnessSkillAwsSkillsSource"


HarnessSkill: TypeAlias = (
    HarnessSkillPathMember
    | HarnessSkillS3Member
    | HarnessSkillGitMember
    | HarnessSkillAwsSkillsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessSkill) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessSkill: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "path" in value:
        return {"path": value["path"]}
    elif "s3" in value:
        import capo_bedrock_agentcore.types.harness_skill_s3_source

        return {
            "s3": capo_bedrock_agentcore.types.harness_skill_s3_source._serialize_json(
                value["s3"]
            )
        }
    elif "git" in value:
        import capo_bedrock_agentcore.types.harness_skill_git_source

        return {
            "git": capo_bedrock_agentcore.types.harness_skill_git_source._serialize_json(
                value["git"]
            )
        }
    elif "awsSkills" in value:
        import capo_bedrock_agentcore.types.harness_skill_aws_skills_source

        return {
            "awsSkills": capo_bedrock_agentcore.types.harness_skill_aws_skills_source._serialize_json(
                value["awsSkills"]
            )
        }
    else:
        raise SerializationError("HarnessSkill: no variant present")
