"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#MigrationAlert``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.migration_alert_details
    import capo_lex_model_building_service.types.migration_alert_message
    import capo_lex_model_building_service.types.migration_alert_reference_ur_ls
    import capo_lex_model_building_service.types.migration_alert_type


class MigrationAlert(TypedDict, closed=True):
    type: NotRequired[
        "capo_lex_model_building_service.types.migration_alert_type.MigrationAlertType"
    ]
    """<p>The type of alert. There are two kinds of alerts:</p> <ul> <li> <p> <code>ERROR</code> - There was an issue with the migration that can't be resolved. The migration stops.</p> </li> <li> <p> <code>WARN</code> - There was an issue with the migration that requires manual changes to the new Amazon Lex V2 bot. The migration continues.</p> </li> </ul>"""
    message: NotRequired[
        "capo_lex_model_building_service.types.migration_alert_message.MigrationAlertMessage"
    ]
    """<p>A message that describes why the alert was issued.</p>"""
    details: NotRequired[
        "capo_lex_model_building_service.types.migration_alert_details.MigrationAlertDetails"
    ]
    """<p>Additional details about the alert.</p>"""
    reference_ur_ls: NotRequired[
        "capo_lex_model_building_service.types.migration_alert_reference_ur_ls.MigrationAlertReferenceURLs"
    ]
    """<p>A link to the Amazon Lex documentation that describes how to resolve the alert.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MigrationAlert:
    out: MigrationAlert = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_lex_model_building_service.types.migration_alert_type

        out["type"] = (
            capo_lex_model_building_service.types.migration_alert_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("details") is not None:
        import capo_lex_model_building_service.types.migration_alert_details

        out["details"] = (
            capo_lex_model_building_service.types.migration_alert_details._deserialize_json(
                data["details"]
            )
        )
    if data.get("referenceURLs") is not None:
        import capo_lex_model_building_service.types.migration_alert_reference_ur_ls

        out["reference_ur_ls"] = (
            capo_lex_model_building_service.types.migration_alert_reference_ur_ls._deserialize_json(
                data["referenceURLs"]
            )
        )
    return out
