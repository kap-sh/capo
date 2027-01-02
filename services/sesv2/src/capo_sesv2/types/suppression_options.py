"""Generated from Smithy shape ``com.amazonaws.sesv2#SuppressionOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.suppression_list_reasons
    import capo_sesv2.types.suppression_list_scope
    import capo_sesv2.types.suppression_validation_options


class SuppressionOptions(TypedDict, closed=True):
    suppressed_reasons: NotRequired[
        "capo_sesv2.types.suppression_list_reasons.SuppressionListReasons"
    ]
    """<p>A list that contains the reasons that email addresses are automatically added to the suppression list for your account or for a specific tenant. This list can contain any or all of the following:</p> <ul> <li> <p> <code>COMPLAINT</code> – Amazon SES adds an email address to the suppression list for your account or for a specific tenant when a message sent to that address results in a complaint.</p> </li> <li> <p> <code>BOUNCE</code> – Amazon SES adds an email address to the suppression list for your account or for a specific tenant when a message sent to that address results in a hard bounce.</p> </li> </ul>"""
    suppression_scope: NotRequired[
        "capo_sesv2.types.suppression_list_scope.SuppressionListScope"
    ]
    """<p>The suppression scope for the configuration set. This overrides the tenant or account suppression scope for emails sent using this configuration set. Can be one of the following:</p> <ul> <li> <p> <code>TENANT</code> – Use the tenant's suppression list.</p> </li> <li> <p> <code>ACCOUNT</code> – Use the account-level suppression list.</p> </li> </ul>"""
    validation_options: NotRequired[
        "capo_sesv2.types.suppression_validation_options.SuppressionValidationOptions"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: SuppressionOptions) -> dict:
    out: dict = {}
    if "suppressed_reasons" in value:
        import capo_sesv2.types.suppression_list_reasons

        out["SuppressedReasons"] = (
            capo_sesv2.types.suppression_list_reasons._serialize_json(
                value["suppressed_reasons"]
            )
        )
    if "suppression_scope" in value:
        import capo_sesv2.types.suppression_list_scope

        out["SuppressionScope"] = (
            capo_sesv2.types.suppression_list_scope._serialize_json(
                value["suppression_scope"]
            )
        )
    if "validation_options" in value:
        import capo_sesv2.types.suppression_validation_options

        out["ValidationOptions"] = (
            capo_sesv2.types.suppression_validation_options._serialize_json(
                value["validation_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SuppressionOptions:
    out: SuppressionOptions = {}  # type: ignore[typeddict-item]
    if data.get("SuppressedReasons") is not None:
        import capo_sesv2.types.suppression_list_reasons

        out["suppressed_reasons"] = (
            capo_sesv2.types.suppression_list_reasons._deserialize_json(
                data["SuppressedReasons"]
            )
        )
    if data.get("SuppressionScope") is not None:
        import capo_sesv2.types.suppression_list_scope

        out["suppression_scope"] = (
            capo_sesv2.types.suppression_list_scope._deserialize_json(
                data["SuppressionScope"]
            )
        )
    if data.get("ValidationOptions") is not None:
        import capo_sesv2.types.suppression_validation_options

        out["validation_options"] = (
            capo_sesv2.types.suppression_validation_options._deserialize_json(
                data["ValidationOptions"]
            )
        )
    return out
