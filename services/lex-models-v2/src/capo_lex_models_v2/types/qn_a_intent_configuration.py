"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#QnAIntentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bedrock_model_specification
    import capo_lex_models_v2.types.data_source_configuration


class QnAIntentConfiguration(TypedDict, closed=True):
    data_source_configuration: NotRequired[
        "capo_lex_models_v2.types.data_source_configuration.DataSourceConfiguration"
    ]
    """<p>Contains details about the configuration of the data source used for the <code>AMAZON.QnAIntent</code>.</p>"""
    bedrock_model_configuration: NotRequired[
        "capo_lex_models_v2.types.bedrock_model_specification.BedrockModelSpecification"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: QnAIntentConfiguration) -> dict:
    out: dict = {}
    if "data_source_configuration" in value:
        import capo_lex_models_v2.types.data_source_configuration

        out["dataSourceConfiguration"] = (
            capo_lex_models_v2.types.data_source_configuration._serialize_json(
                value["data_source_configuration"]
            )
        )
    if "bedrock_model_configuration" in value:
        import capo_lex_models_v2.types.bedrock_model_specification

        out["bedrockModelConfiguration"] = (
            capo_lex_models_v2.types.bedrock_model_specification._serialize_json(
                value["bedrock_model_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> QnAIntentConfiguration:
    out: QnAIntentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("dataSourceConfiguration") is not None:
        import capo_lex_models_v2.types.data_source_configuration

        out["data_source_configuration"] = (
            capo_lex_models_v2.types.data_source_configuration._deserialize_json(
                data["dataSourceConfiguration"]
            )
        )
    if data.get("bedrockModelConfiguration") is not None:
        import capo_lex_models_v2.types.bedrock_model_specification

        out["bedrock_model_configuration"] = (
            capo_lex_models_v2.types.bedrock_model_specification._deserialize_json(
                data["bedrockModelConfiguration"]
            )
        )
    return out
