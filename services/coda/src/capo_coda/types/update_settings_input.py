"""Generated from Smithy shape ``com.amazonaws.coda#UpdateSettingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.client_token
    import capo_coda.types.session_context_mapping


class UpdateSettingsInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    session_context_mapping: (
        "capo_coda.types.session_context_mapping.SessionContextMapping"
    )
    """<p>The new session context mapping.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdateSettingsInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    import capo_coda.types.session_context_mapping

    out["SessionContextMapping"] = (
        capo_coda.types.session_context_mapping.serialize_aws_json_1_0(
            value["session_context_mapping"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> UpdateSettingsInput:
    out: UpdateSettingsInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("SessionContextMapping") is not None:
        import capo_coda.types.session_context_mapping

        out["session_context_mapping"] = (
            capo_coda.types.session_context_mapping.deserialize_aws_json_1_0(
                data["SessionContextMapping"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateSettingsInput.session_context_mapping required"
        )
    return out
