"""Generated from Smithy shape ``com.amazonaws.ecs#DeleteAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.attributes


class DeleteAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired["capo_ecs.types.attributes.Attributes"]
    """<p>A list of attribute objects that were successfully deleted from your resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteAttributesResponse:
    out: DeleteAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_ecs.types.attributes

        out["attributes"] = capo_ecs.types.attributes._deserialize_aws_json_1_1(
            data["attributes"]
        )
    return out
