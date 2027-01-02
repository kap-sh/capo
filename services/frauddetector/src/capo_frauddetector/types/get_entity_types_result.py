"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetEntityTypesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.entity_type_list
    import capo_frauddetector.types.string


class GetEntityTypesResult(TypedDict, closed=True):
    entity_types: NotRequired[
        "capo_frauddetector.types.entity_type_list.entityTypeList"
    ]
    """<p>An array of entity types.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetEntityTypesResult:
    out: GetEntityTypesResult = {}  # type: ignore[typeddict-item]
    if data.get("entityTypes") is not None:
        import capo_frauddetector.types.entity_type_list

        out["entity_types"] = (
            capo_frauddetector.types.entity_type_list._deserialize_aws_json_1_1(
                data["entityTypes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
