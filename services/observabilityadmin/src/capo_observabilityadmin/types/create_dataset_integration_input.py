"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#CreateDatasetIntegrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_arn
    import capo_observabilityadmin.types.tag_map_input


class CreateDatasetIntegrationInput(TypedDict, closed=True):
    role_arn: "capo_observabilityadmin.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that grants Amazon CloudWatch permission to access the resources needed for the dataset integration.</p>"""
    tags: NotRequired["capo_observabilityadmin.types.tag_map_input.TagMapInput"]
    """<p>The key-value pairs to associate with the dataset integration resource for categorization and management purposes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDatasetIntegrationInput) -> dict:
    out: dict = {}
    out["RoleArn"] = value["role_arn"]
    if "tags" in value:
        import capo_observabilityadmin.types.tag_map_input

        out["Tags"] = capo_observabilityadmin.types.tag_map_input._serialize_json(
            value["tags"]
        )
    return out
