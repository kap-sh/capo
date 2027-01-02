"""Generated from Smithy shape ``com.amazonaws.proton#UpdateServiceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.service


class UpdateServiceOutput(TypedDict, closed=True):
    service: "capo_proton.types.service.Service"
    """<p>The service detail data that's returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateServiceOutput:
    out: UpdateServiceOutput = {}  # type: ignore[typeddict-item]
    if data.get("service") is not None:
        import capo_proton.types.service

        out["service"] = capo_proton.types.service._deserialize_aws_json_1_0(
            data["service"]
        )
    else:
        raise DeserializationError("UpdateServiceOutput.service required")
    return out


def _redact_sensitive(value: UpdateServiceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service" in value:
        import capo_proton.types.service

        out["service"] = capo_proton.types.service._redact_sensitive(value["service"])
    return out
