"""Generated from Smithy shape ``com.amazonaws.quicksight#AuthConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.authentication_metadata
    import capo_quicksight.types.connection_auth_type


class AuthConfig(TypedDict, closed=True):
    authentication_type: "capo_quicksight.types.connection_auth_type.ConnectionAuthType"
    """<p>The type of authentication method.</p>"""
    authentication_metadata: (
        "capo_quicksight.types.authentication_metadata.AuthenticationMetadata"
    )
    """<p>The authentication metadata containing the specific configuration for the chosen authentication type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthConfig) -> dict:
    out: dict = {}
    import capo_quicksight.types.connection_auth_type

    out["AuthenticationType"] = (
        capo_quicksight.types.connection_auth_type._serialize_json(
            value["authentication_type"]
        )
    )
    import capo_quicksight.types.authentication_metadata

    out["AuthenticationMetadata"] = (
        capo_quicksight.types.authentication_metadata._serialize_json(
            value["authentication_metadata"]
        )
    )
    return out


def _redact_sensitive(value: AuthConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication_metadata" in value:
        import capo_quicksight.types.authentication_metadata

        out["authentication_metadata"] = (
            capo_quicksight.types.authentication_metadata._redact_sensitive(
                value["authentication_metadata"]
            )
        )
    return out
