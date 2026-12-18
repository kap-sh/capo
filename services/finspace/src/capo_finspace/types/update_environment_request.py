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
def serialize_json(value: UpdateEnvironmentRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "federation_mode" in value:
        import capo_finspace.types.federation_mode

        out["federationMode"] = capo_finspace.types.federation_mode.serialize_json(
            value["federation_mode"]
        )
    if "federation_parameters" in value:
        import capo_finspace.types.federation_parameters

        out["federationParameters"] = (
            capo_finspace.types.federation_parameters.serialize_json(
                value["federation_parameters"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateEnvironmentRequest:
    out: UpdateEnvironmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("federationMode") is not None:
        import capo_finspace.types.federation_mode

        out["federation_mode"] = capo_finspace.types.federation_mode.deserialize_json(
            data["federationMode"]
        )
    if data.get("federationParameters") is not None:
        import capo_finspace.types.federation_parameters

        out["federation_parameters"] = (
            capo_finspace.types.federation_parameters.deserialize_json(
                data["federationParameters"]
            )
        )
    return out
