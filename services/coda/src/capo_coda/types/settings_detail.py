"""Generated from Smithy shape ``com.amazonaws.coda#SettingsDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.session_context_mapping
    import capo_coda.types.timestamp


class SettingsDetail(TypedDict, closed=True):
    session_context_mapping: (
        "capo_coda.types.session_context_mapping.SessionContextMapping"
    )
    """<p>The session context mapping of the account.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the settings were created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the settings were last updated.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SettingsDetail) -> dict:
    out: dict = {}
    import capo_coda.types.session_context_mapping

    out["SessionContextMapping"] = (
        capo_coda.types.session_context_mapping.serialize_aws_json_1_0(
            value["session_context_mapping"]
        )
    )
    import capo_coda.types.timestamp

    out["CreatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["created_at"]
    )
    import capo_coda.types.timestamp

    out["UpdatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["updated_at"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> SettingsDetail:
    out: SettingsDetail = {}  # type: ignore[typeddict-item]
    if data.get("SessionContextMapping") is not None:
        import capo_coda.types.session_context_mapping

        out["session_context_mapping"] = (
            capo_coda.types.session_context_mapping.deserialize_aws_json_1_0(
                data["SessionContextMapping"]
            )
        )
    else:
        raise DeserializationError("SettingsDetail.session_context_mapping required")
    if data.get("CreatedAt") is not None:
        import capo_coda.types.timestamp

        out["created_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_coda.types.timestamp

        out["updated_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
