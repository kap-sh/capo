"""Generated from Smithy shape ``com.amazonaws.acm#ValidityWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime


class ValidityWindow(TypedDict, closed=True):
    not_before: "datetime.datetime"
    """The start of the validity period."""
    not_after: "datetime.datetime"
    """The end of the validity period."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ValidityWindow) -> dict:
    out: dict = {}
    import capo_acm.types._prelude.timestamp

    out["NotBefore"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["not_before"]
    )
    import capo_acm.types._prelude.timestamp

    out["NotAfter"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["not_after"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> ValidityWindow:
    out: ValidityWindow = {}  # type: ignore[typeddict-item]
    if data.get("NotBefore") is not None:
        import capo_acm.types._prelude.timestamp

        out["not_before"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["NotBefore"]
        )
    else:
        import datetime

        out["not_before"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("NotAfter") is not None:
        import capo_acm.types._prelude.timestamp

        out["not_after"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["NotAfter"]
        )
    else:
        import datetime

        out["not_after"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
