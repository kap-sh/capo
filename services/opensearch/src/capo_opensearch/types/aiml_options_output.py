"""Generated from Smithy shape ``com.amazonaws.opensearch#AIMLOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.natural_language_query_generation_options_output
    import capo_opensearch.types.s3_vectors_engine
    import capo_opensearch.types.serverless_vector_acceleration


class AIMLOptionsOutput(TypedDict, closed=True):
    natural_language_query_generation_options: NotRequired[
        "capo_opensearch.types.natural_language_query_generation_options_output.NaturalLanguageQueryGenerationOptionsOutput"
    ]
    """<p>Container for parameters required for natural language query generation on the specified domain.</p>"""
    s3_vectors_engine: NotRequired[
        "capo_opensearch.types.s3_vectors_engine.S3VectorsEngine"
    ]
    """<p>Container for parameters representing the state of S3 vectors engine features on the specified domain.</p>"""
    serverless_vector_acceleration: NotRequired[
        "capo_opensearch.types.serverless_vector_acceleration.ServerlessVectorAcceleration"
    ]
    """<p>The current serverless vector acceleration configuration for the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AIMLOptionsOutput:
    out: AIMLOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NaturalLanguageQueryGenerationOptions") is not None:
        import capo_opensearch.types.natural_language_query_generation_options_output

        out["natural_language_query_generation_options"] = (
            capo_opensearch.types.natural_language_query_generation_options_output._deserialize_json(
                data["NaturalLanguageQueryGenerationOptions"]
            )
        )
    if data.get("S3VectorsEngine") is not None:
        import capo_opensearch.types.s3_vectors_engine

        out["s3_vectors_engine"] = (
            capo_opensearch.types.s3_vectors_engine._deserialize_json(
                data["S3VectorsEngine"]
            )
        )
    if data.get("ServerlessVectorAcceleration") is not None:
        import capo_opensearch.types.serverless_vector_acceleration

        out["serverless_vector_acceleration"] = (
            capo_opensearch.types.serverless_vector_acceleration._deserialize_json(
                data["ServerlessVectorAcceleration"]
            )
        )
    return out
