"""Generated from Smithy shape ``com.amazonaws.ssm#OpsEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_entity_id
    import capo_ssm.types.ops_entity_item_map


class OpsEntity(TypedDict, closed=True):
    id: NotRequired["capo_ssm.types.ops_entity_id.OpsEntityId"]
    """<p>The query ID.</p>"""
    data: NotRequired["capo_ssm.types.ops_entity_item_map.OpsEntityItemMap"]
    """<p>The data returned by the query.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OpsEntity:
    out: OpsEntity = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Data") is not None:
        import capo_ssm.types.ops_entity_item_map

        out["data"] = capo_ssm.types.ops_entity_item_map._deserialize_aws_json_1_1(
            data["Data"]
        )
    return out
