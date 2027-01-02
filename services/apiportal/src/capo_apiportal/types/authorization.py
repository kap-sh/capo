"""Generated from Smithy shape ``com.amazonaws.apiportal#Authorization``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.authorization_config
    import capo_apiportal.types.fine_grained_access_control


class Authorization(TypedDict, closed=True):
    authorization_config: (
        "capo_apiportal.types.authorization_config.AuthorizationConfig"
    )
    fine_grained_access_control: (
        "capo_apiportal.types.fine_grained_access_control.FineGrainedAccessControl"
    )
    """Whether access to individual products in the portal is controlled per reader."""


# --- restJson1 ser/de ---
def _serialize_json(value: Authorization) -> dict:
    out: dict = {}
    import capo_apiportal.types.authorization_config

    out["authorizationConfig"] = (
        capo_apiportal.types.authorization_config._serialize_json(
            value["authorization_config"]
        )
    )
    import capo_apiportal.types.fine_grained_access_control

    out["fineGrainedAccessControl"] = (
        capo_apiportal.types.fine_grained_access_control._serialize_json(
            value["fine_grained_access_control"]
        )
    )
    return out


def _deserialize_json(data: dict) -> Authorization:
    out: Authorization = {}  # type: ignore[typeddict-item]
    if data.get("authorizationConfig") is not None:
        import capo_apiportal.types.authorization_config

        out["authorization_config"] = (
            capo_apiportal.types.authorization_config._deserialize_json(
                data["authorizationConfig"]
            )
        )
    else:
        out["authorization_config"] = {"$unknown": {"name": ""}}
    if data.get("fineGrainedAccessControl") is not None:
        import capo_apiportal.types.fine_grained_access_control

        out["fine_grained_access_control"] = (
            capo_apiportal.types.fine_grained_access_control._deserialize_json(
                data["fineGrainedAccessControl"]
            )
        )
    else:
        import typing

        out["fine_grained_access_control"] = typing.cast(
            "capo_apiportal.types.fine_grained_access_control.FineGrainedAccessControl",
            "",
        )
    return out
