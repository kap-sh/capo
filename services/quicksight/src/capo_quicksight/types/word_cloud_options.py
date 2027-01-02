"""Generated from Smithy shape ``com.amazonaws.quicksight#WordCloudOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.word_cloud_cloud_layout
    import capo_quicksight.types.word_cloud_maximum_string_length
    import capo_quicksight.types.word_cloud_word_casing
    import capo_quicksight.types.word_cloud_word_orientation
    import capo_quicksight.types.word_cloud_word_padding
    import capo_quicksight.types.word_cloud_word_scaling


class WordCloudOptions(TypedDict, closed=True):
    word_orientation: NotRequired[
        "capo_quicksight.types.word_cloud_word_orientation.WordCloudWordOrientation"
    ]
    """<p>The word orientation options (horizontal, horizontal_and_vertical) for the words in a word cloud.</p>"""
    word_scaling: NotRequired[
        "capo_quicksight.types.word_cloud_word_scaling.WordCloudWordScaling"
    ]
    """<p>The word scaling options (emphasize, normal) for the words in a word cloud.</p>"""
    cloud_layout: NotRequired[
        "capo_quicksight.types.word_cloud_cloud_layout.WordCloudCloudLayout"
    ]
    """<p>The cloud layout options (fluid, normal) of a word cloud.</p>"""
    word_casing: NotRequired[
        "capo_quicksight.types.word_cloud_word_casing.WordCloudWordCasing"
    ]
    """<p>The word casing options (lower_case, existing_case) for the words in a word cloud.</p>"""
    word_padding: NotRequired[
        "capo_quicksight.types.word_cloud_word_padding.WordCloudWordPadding"
    ]
    """<p>The word padding options (none, small, medium, large) for the words in a word cloud.</p>"""
    maximum_string_length: NotRequired[
        "capo_quicksight.types.word_cloud_maximum_string_length.WordCloudMaximumStringLength"
    ]
    """<p>The length limit of each word from 1-100.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WordCloudOptions) -> dict:
    out: dict = {}
    if "word_orientation" in value:
        import capo_quicksight.types.word_cloud_word_orientation

        out["WordOrientation"] = (
            capo_quicksight.types.word_cloud_word_orientation._serialize_json(
                value["word_orientation"]
            )
        )
    if "word_scaling" in value:
        import capo_quicksight.types.word_cloud_word_scaling

        out["WordScaling"] = (
            capo_quicksight.types.word_cloud_word_scaling._serialize_json(
                value["word_scaling"]
            )
        )
    if "cloud_layout" in value:
        import capo_quicksight.types.word_cloud_cloud_layout

        out["CloudLayout"] = (
            capo_quicksight.types.word_cloud_cloud_layout._serialize_json(
                value["cloud_layout"]
            )
        )
    if "word_casing" in value:
        import capo_quicksight.types.word_cloud_word_casing

        out["WordCasing"] = (
            capo_quicksight.types.word_cloud_word_casing._serialize_json(
                value["word_casing"]
            )
        )
    if "word_padding" in value:
        import capo_quicksight.types.word_cloud_word_padding

        out["WordPadding"] = (
            capo_quicksight.types.word_cloud_word_padding._serialize_json(
                value["word_padding"]
            )
        )
    if "maximum_string_length" in value:
        out["MaximumStringLength"] = value["maximum_string_length"]
    return out


def _deserialize_json(data: dict) -> WordCloudOptions:
    out: WordCloudOptions = {}  # type: ignore[typeddict-item]
    if data.get("WordOrientation") is not None:
        import capo_quicksight.types.word_cloud_word_orientation

        out["word_orientation"] = (
            capo_quicksight.types.word_cloud_word_orientation._deserialize_json(
                data["WordOrientation"]
            )
        )
    if data.get("WordScaling") is not None:
        import capo_quicksight.types.word_cloud_word_scaling

        out["word_scaling"] = (
            capo_quicksight.types.word_cloud_word_scaling._deserialize_json(
                data["WordScaling"]
            )
        )
    if data.get("CloudLayout") is not None:
        import capo_quicksight.types.word_cloud_cloud_layout

        out["cloud_layout"] = (
            capo_quicksight.types.word_cloud_cloud_layout._deserialize_json(
                data["CloudLayout"]
            )
        )
    if data.get("WordCasing") is not None:
        import capo_quicksight.types.word_cloud_word_casing

        out["word_casing"] = (
            capo_quicksight.types.word_cloud_word_casing._deserialize_json(
                data["WordCasing"]
            )
        )
    if data.get("WordPadding") is not None:
        import capo_quicksight.types.word_cloud_word_padding

        out["word_padding"] = (
            capo_quicksight.types.word_cloud_word_padding._deserialize_json(
                data["WordPadding"]
            )
        )
    if data.get("MaximumStringLength") is not None:
        out["maximum_string_length"] = data["MaximumStringLength"]
    return out
