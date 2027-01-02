"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessSkill``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_skill_aws_skills_source
    import capo_bedrock_agentcore_control.types.harness_skill_git_source
    import capo_bedrock_agentcore_control.types.harness_skill_path
    import capo_bedrock_agentcore_control.types.harness_skill_s3_source


class HarnessSkillPathMember(TypedDict, closed=True):
    path: "capo_bedrock_agentcore_control.types.harness_skill_path.HarnessSkillPath"


class HarnessSkillS3Member(TypedDict, closed=True):
    s3: "capo_bedrock_agentcore_control.types.harness_skill_s3_source.HarnessSkillS3Source"


class HarnessSkillGitMember(TypedDict, closed=True):
    git: "capo_bedrock_agentcore_control.types.harness_skill_git_source.HarnessSkillGitSource"


class HarnessSkillAwsSkillsMember(TypedDict, closed=True):
    awsSkills: "capo_bedrock_agentcore_control.types.harness_skill_aws_skills_source.HarnessSkillAwsSkillsSource"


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
        import capo_bedrock_agentcore_control.types.harness_skill_s3_source

        return {
            "s3": capo_bedrock_agentcore_control.types.harness_skill_s3_source._serialize_json(
                value["s3"]
            )
        }
    elif "git" in value:
        import capo_bedrock_agentcore_control.types.harness_skill_git_source

        return {
            "git": capo_bedrock_agentcore_control.types.harness_skill_git_source._serialize_json(
                value["git"]
            )
        }
    elif "awsSkills" in value:
        import capo_bedrock_agentcore_control.types.harness_skill_aws_skills_source

        return {
            "awsSkills": capo_bedrock_agentcore_control.types.harness_skill_aws_skills_source._serialize_json(
                value["awsSkills"]
            )
        }
    else:
        raise SerializationError("HarnessSkill: no variant present")


def _deserialize_json(data: dict) -> HarnessSkill:
    if data.get("path") is not None:
        return {"path": data["path"]}
    elif data.get("s3") is not None:
        import capo_bedrock_agentcore_control.types.harness_skill_s3_source

        return {
            "s3": capo_bedrock_agentcore_control.types.harness_skill_s3_source._deserialize_json(
                data["s3"]
            )
        }
    elif data.get("git") is not None:
        import capo_bedrock_agentcore_control.types.harness_skill_git_source

        return {
            "git": capo_bedrock_agentcore_control.types.harness_skill_git_source._deserialize_json(
                data["git"]
            )
        }
    elif data.get("awsSkills") is not None:
        import capo_bedrock_agentcore_control.types.harness_skill_aws_skills_source

        return {
            "awsSkills": capo_bedrock_agentcore_control.types.harness_skill_aws_skills_source._deserialize_json(
                data["awsSkills"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("HarnessSkill: no recognized variant key")
