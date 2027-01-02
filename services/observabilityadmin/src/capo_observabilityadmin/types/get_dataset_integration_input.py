"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#GetDatasetIntegrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_arn


class GetDatasetIntegrationInput(TypedDict, closed=True):
    arn: "capo_observabilityadmin.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the dataset integration to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDatasetIntegrationInput) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    return out
