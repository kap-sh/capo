"""Generated from Smithy shape ``com.amazonaws.assurance#StatusOverride``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.justification
    import capo_assurance.types.status_override_actor
    import capo_assurance.types.status_override_type


class StatusOverride(TypedDict, closed=True):
    type: "capo_assurance.types.status_override_type.StatusOverrideType"
    """<p>The decision.</p>"""
    justification: "capo_assurance.types.justification.Justification"
    """<p>The justification supplied with the decision.</p>"""
    declared_by: "capo_assurance.types.status_override_actor.StatusOverrideActor"
    """<p>The principal who declared the decision. If you sign in through AWS IAM Identity Center, this is your user identifier. Otherwise, it's the ARN of the AWS Identity and Access Management (IAM) principal that you used to make the request.</p>"""
    declared_at: "datetime.datetime"
    """<p>The time when the decision was declared. AWS Assurance sets this value and updates it each time you declare the decision again.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StatusOverride) -> dict:
    out: dict = {}
    import capo_assurance.types.status_override_type

    out["type"] = capo_assurance.types.status_override_type.serialize_cbor(
        value["type"]
    )
    out["justification"] = value["justification"]
    out["declaredBy"] = value["declared_by"]
    import capo_assurance.types._prelude.timestamp

    out["declaredAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["declared_at"]
    )
    return out


def deserialize_cbor(data: dict) -> StatusOverride:
    out: StatusOverride = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.status_override_type

        out["type"] = capo_assurance.types.status_override_type.deserialize_cbor(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_assurance.types.status_override_type.StatusOverrideType", ""
        )
    if data.get("justification") is not None:
        out["justification"] = data["justification"]
    else:
        out["justification"] = ""
    if data.get("declaredBy") is not None:
        out["declared_by"] = data["declaredBy"]
    else:
        out["declared_by"] = ""
    if data.get("declaredAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["declared_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["declaredAt"]
        )
    else:
        import datetime

        out["declared_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def redact_sensitive(value: StatusOverride) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "justification" in value:
        out["justification"] = "*** Sensitive Data Redacted ***"
    return out
