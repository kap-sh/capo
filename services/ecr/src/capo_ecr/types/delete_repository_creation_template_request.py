"""Generated from Smithy shape ``com.amazonaws.ecr#DeleteRepositoryCreationTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.prefix


class DeleteRepositoryCreationTemplateRequest(TypedDict, closed=True):
    prefix: "capo_ecr.types.prefix.Prefix"
    """<p>The repository namespace prefix associated with the repository creation template.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteRepositoryCreationTemplateRequest) -> dict:
    out: dict = {}
    out["prefix"] = value["prefix"]
    return out
