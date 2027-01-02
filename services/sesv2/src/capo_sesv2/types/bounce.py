"""Generated from Smithy shape ``com.amazonaws.sesv2#Bounce``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.bounce_sub_type
    import capo_sesv2.types.bounce_type
    import capo_sesv2.types.diagnostic_code


class Bounce(TypedDict, closed=True):
    bounce_type: NotRequired["capo_sesv2.types.bounce_type.BounceType"]
    """<p>The type of the bounce, as determined by SES. Can be one of <code>UNDETERMINED</code>, <code>TRANSIENT</code>, or <code>PERMANENT</code> </p>"""
    bounce_sub_type: NotRequired["capo_sesv2.types.bounce_sub_type.BounceSubType"]
    """<p>The subtype of the bounce, as determined by SES.</p>"""
    diagnostic_code: NotRequired["capo_sesv2.types.diagnostic_code.DiagnosticCode"]
    """<p>The status code issued by the reporting Message Transfer Authority (MTA). This field only appears if a delivery status notification (DSN) was attached to the bounce and the <code>Diagnostic-Code</code> was provided in the DSN. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Bounce:
    out: Bounce = {}  # type: ignore[typeddict-item]
    if data.get("BounceType") is not None:
        import capo_sesv2.types.bounce_type

        out["bounce_type"] = capo_sesv2.types.bounce_type._deserialize_json(
            data["BounceType"]
        )
    if data.get("BounceSubType") is not None:
        out["bounce_sub_type"] = data["BounceSubType"]
    if data.get("DiagnosticCode") is not None:
        out["diagnostic_code"] = data["DiagnosticCode"]
    return out
