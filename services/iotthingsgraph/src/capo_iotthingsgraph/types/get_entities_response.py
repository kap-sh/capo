"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#GetEntitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.entity_descriptions


class GetEntitiesResponse(TypedDict, closed=True):
    descriptions: NotRequired[
        "capo_iotthingsgraph.types.entity_descriptions.EntityDescriptions"
    ]
    """<p>An array of descriptions for the specified entities.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetEntitiesResponse:
    out: GetEntitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("descriptions") is not None:
        import capo_iotthingsgraph.types.entity_descriptions

        out["descriptions"] = (
            capo_iotthingsgraph.types.entity_descriptions._deserialize_aws_json_1_1(
                data["descriptions"]
            )
        )
    return out
