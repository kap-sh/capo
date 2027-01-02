"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#DeleteTrainingDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.training_dataset_arn


class DeleteTrainingDatasetRequest(TypedDict, closed=True):
    training_dataset_arn: (
        "capo_cleanroomsml.types.training_dataset_arn.TrainingDatasetArn"
    )
    """<p>The Amazon Resource Name (ARN) of the training dataset that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTrainingDatasetRequest) -> dict:
    out: dict = {}
    return out
