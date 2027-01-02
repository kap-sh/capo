"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateSourceAnalysis``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.data_set_reference_list
    import capo_quicksight.types.topic_reference_list


class TemplateSourceAnalysis(TypedDict, closed=True):
    arn: "capo_quicksight.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    data_set_references: (
        "capo_quicksight.types.data_set_reference_list.DataSetReferenceList"
    )
    """<p>A structure containing information about the dataset references used as placeholders in the template.</p>"""
    topic_references: NotRequired[
        "capo_quicksight.types.topic_reference_list.TopicReferenceList"
    ]
    """<p>A structure containing information about the topic references used as placeholders in the template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateSourceAnalysis) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    import capo_quicksight.types.data_set_reference_list

    out["DataSetReferences"] = (
        capo_quicksight.types.data_set_reference_list._serialize_json(
            value["data_set_references"]
        )
    )
    if "topic_references" in value:
        import capo_quicksight.types.topic_reference_list

        out["TopicReferences"] = (
            capo_quicksight.types.topic_reference_list._serialize_json(
                value["topic_references"]
            )
        )
    return out
