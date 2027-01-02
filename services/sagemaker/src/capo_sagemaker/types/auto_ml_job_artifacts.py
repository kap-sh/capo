"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLJobArtifacts``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.candidate_definition_notebook_location
    import capo_sagemaker.types.data_exploration_notebook_location


class AutoMLJobArtifacts(TypedDict, closed=True):
    candidate_definition_notebook_location: NotRequired[
        "capo_sagemaker.types.candidate_definition_notebook_location.CandidateDefinitionNotebookLocation"
    ]
    """<p>The URL of the notebook location.</p>"""
    data_exploration_notebook_location: NotRequired[
        "capo_sagemaker.types.data_exploration_notebook_location.DataExplorationNotebookLocation"
    ]
    """<p>The URL of the notebook location.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoMLJobArtifacts:
    out: AutoMLJobArtifacts = {}  # type: ignore[typeddict-item]
    if data.get("CandidateDefinitionNotebookLocation") is not None:
        out["candidate_definition_notebook_location"] = data[
            "CandidateDefinitionNotebookLocation"
        ]
    if data.get("DataExplorationNotebookLocation") is not None:
        out["data_exploration_notebook_location"] = data[
            "DataExplorationNotebookLocation"
        ]
    return out
