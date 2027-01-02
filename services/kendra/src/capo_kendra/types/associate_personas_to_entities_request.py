"""Generated from Smithy shape ``com.amazonaws.kendra#AssociatePersonasToEntitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.entity_persona_configuration_list
    import capo_kendra.types.experience_id
    import capo_kendra.types.index_id


class AssociatePersonasToEntitiesRequest(TypedDict, closed=True):
    id: "capo_kendra.types.experience_id.ExperienceId"
    """<p>The identifier of your Amazon Kendra experience.</p>"""
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index for your Amazon Kendra experience.</p>"""
    personas: "capo_kendra.types.entity_persona_configuration_list.EntityPersonaConfigurationList"
    """<p>The personas that define the specific permissions of users or groups in your IAM Identity Center identity source. The available personas or access roles are <code>Owner</code> and <code>Viewer</code>. For more information on these personas, see <a href="https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html#access-search-experience">Providing access to your search page</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociatePersonasToEntitiesRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["IndexId"] = value["index_id"]
    import capo_kendra.types.entity_persona_configuration_list

    out["Personas"] = (
        capo_kendra.types.entity_persona_configuration_list._serialize_aws_json_1_1(
            value["personas"]
        )
    )
    return out
