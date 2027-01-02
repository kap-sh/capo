"""Generated from Smithy shape ``com.amazonaws.finspace#UpdateEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.description
    import capo_finspace.types.environment_name
    import capo_finspace.types.federation_mode
    import capo_finspace.types.federation_parameters
    import capo_finspace.types.id_type


class UpdateEnvironmentRequest(TypedDict, closed=True):
    environment_id: "capo_finspace.types.id_type.IdType"
    """<p>The identifier of the FinSpace environment.</p>"""
    name: NotRequired["capo_finspace.types.environment_name.EnvironmentName"]
    """<p>The name of the environment.</p>"""
    description: NotRequired["capo_finspace.types.description.Description"]
    """<p>The description of the environment.</p>"""
    federation_mode: NotRequired["capo_finspace.types.federation_mode.FederationMode"]
    """<p>Authentication mode for the environment.</p> <ul> <li> <p> <code>FEDERATED</code> - Users access FinSpace through Single Sign On (SSO) via your Identity provider.</p> </li> <li> <p> <code>LOCAL</code> - Users access FinSpace via email and password managed within the FinSpace environment.</p> </li> </ul>"""
    federation_parameters: NotRequired[
        "capo_finspace.types.federation_parameters.FederationParameters"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateEnvironmentRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "federation_mode" in value:
        import capo_finspace.types.federation_mode

        out["federationMode"] = capo_finspace.types.federation_mode._serialize_json(
            value["federation_mode"]
        )
    if "federation_parameters" in value:
        import capo_finspace.types.federation_parameters

        out["federationParameters"] = (
            capo_finspace.types.federation_parameters._serialize_json(
                value["federation_parameters"]
            )
        )
    return out
