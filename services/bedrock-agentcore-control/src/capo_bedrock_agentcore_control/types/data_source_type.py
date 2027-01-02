"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#DataSourceType``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.inline_examples_source
    import capo_bedrock_agentcore_control.types.s3_source


class DataSourceTypeInlineExamplesMember(TypedDict, closed=True):
    inlineExamples: "capo_bedrock_agentcore_control.types.inline_examples_source.InlineExamplesSource"


class DataSourceTypeS3SourceMember(TypedDict, closed=True):
    s3Source: "capo_bedrock_agentcore_control.types.s3_source.S3Source"


DataSourceType: TypeAlias = (
    DataSourceTypeInlineExamplesMember
    | DataSourceTypeS3SourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DataSourceType) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DataSourceType: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "inlineExamples" in value:
        import capo_bedrock_agentcore_control.types.inline_examples_source

        return {
            "inlineExamples": capo_bedrock_agentcore_control.types.inline_examples_source._serialize_json(
                value["inlineExamples"]
            )
        }
    elif "s3Source" in value:
        import capo_bedrock_agentcore_control.types.s3_source

        return {
            "s3Source": capo_bedrock_agentcore_control.types.s3_source._serialize_json(
                value["s3Source"]
            )
        }
    else:
        raise SerializationError("DataSourceType: no variant present")


def _redact_sensitive(value: DataSourceType) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "inlineExamples" in value:
        import capo_bedrock_agentcore_control.types.inline_examples_source

        out["inlineExamples"] = (
            capo_bedrock_agentcore_control.types.inline_examples_source._redact_sensitive(
                value["inlineExamples"]
            )
        )
    return out
