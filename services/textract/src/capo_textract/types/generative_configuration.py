"""Generated from Smithy shape ``com.amazonaws.textract#GenerativeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.figure_caption_configuration
    import capo_textract.types.summarization_configuration


class GenerativeConfiguration(TypedDict, closed=True):
    summarization: NotRequired[
        "capo_textract.types.summarization_configuration.SummarizationConfiguration"
    ]
    """<p>Controls whether a generative summary of the document is produced. If you omit it, no summary is produced.</p>"""
    figure_caption: NotRequired[
        "capo_textract.types.figure_caption_configuration.FigureCaptionConfiguration"
    ]
    """<p>Controls whether generative captions are produced for figures detected in the document. If you omit it, no figure captions are produced.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GenerativeConfiguration) -> dict:
    out: dict = {}
    if "summarization" in value:
        import capo_textract.types.summarization_configuration

        out["Summarization"] = (
            capo_textract.types.summarization_configuration._serialize_aws_json_1_1(
                value["summarization"]
            )
        )
    if "figure_caption" in value:
        import capo_textract.types.figure_caption_configuration

        out["FigureCaption"] = (
            capo_textract.types.figure_caption_configuration._serialize_aws_json_1_1(
                value["figure_caption"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> GenerativeConfiguration:
    out: GenerativeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Summarization") is not None:
        import capo_textract.types.summarization_configuration

        out["summarization"] = (
            capo_textract.types.summarization_configuration._deserialize_aws_json_1_1(
                data["Summarization"]
            )
        )
    if data.get("FigureCaption") is not None:
        import capo_textract.types.figure_caption_configuration

        out["figure_caption"] = (
            capo_textract.types.figure_caption_configuration._deserialize_aws_json_1_1(
                data["FigureCaption"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GenerativeConfiguration) -> dict:
    out: dict = {}
    if "summarization" in value:
        import capo_textract.types.summarization_configuration

        out["Summarization"] = (
            capo_textract.types.summarization_configuration._serialize_cbor(
                value["summarization"]
            )
        )
    if "figure_caption" in value:
        import capo_textract.types.figure_caption_configuration

        out["FigureCaption"] = (
            capo_textract.types.figure_caption_configuration._serialize_cbor(
                value["figure_caption"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> GenerativeConfiguration:
    out: GenerativeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Summarization") is not None:
        import capo_textract.types.summarization_configuration

        out["summarization"] = (
            capo_textract.types.summarization_configuration._deserialize_cbor(
                data["Summarization"]
            )
        )
    if data.get("FigureCaption") is not None:
        import capo_textract.types.figure_caption_configuration

        out["figure_caption"] = (
            capo_textract.types.figure_caption_configuration._deserialize_cbor(
                data["FigureCaption"]
            )
        )
    return out
