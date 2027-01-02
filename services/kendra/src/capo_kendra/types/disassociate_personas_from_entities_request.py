"""Generated from Smithy shape ``com.amazonaws.kendra#DisassociatePersonasFromEntitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.entity_ids_list
    import capo_kendra.types.experience_id
    import capo_kendra.types.index_id


class DisassociatePersonasFromEntitiesRequest(TypedDict, closed=True):
    id: "capo_kendra.types.experience_id.ExperienceId"
    """<p>The identifier of your Amazon Kendra experience.</p>"""
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index for your Amazon Kendra experience.</p>"""
    entity_ids: "capo_kendra.types.entity_ids_list.EntityIdsList"
    """<p>The identifiers of users or groups in your IAM Identity Center identity source. For example, user IDs could be user emails.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociatePersonasFromEntitiesRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["IndexId"] = value["index_id"]
    import capo_kendra.types.entity_ids_list

    out["EntityIds"] = capo_kendra.types.entity_ids_list._serialize_aws_json_1_1(
        value["entity_ids"]
    )
    return out
