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
def _deserialize_aws_json_1_0(data: dict) -> SettingsDetail:
    out: SettingsDetail = {}  # type: ignore[typeddict-item]
    if data.get("SessionContextMapping") is not None:
        import capo_coda.types.session_context_mapping

        out["session_context_mapping"] = (
            capo_coda.types.session_context_mapping._deserialize_aws_json_1_0(
                data["SessionContextMapping"]
            )
        )
    else:
        raise DeserializationError("SettingsDetail.session_context_mapping required")
    if data.get("CreatedAt") is not None:
        import capo_coda.types.timestamp

        out["created_at"] = capo_coda.types.timestamp._deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_coda.types.timestamp

        out["updated_at"] = capo_coda.types.timestamp._deserialize_aws_json_1_0(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
