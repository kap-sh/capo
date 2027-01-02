"""Generated from Smithy shape ``com.amazonaws.assurance#PutControlStatusOverrideOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.status_override


class PutControlStatusOverrideOutput(TypedDict, closed=True):
    status_override: NotRequired["capo_assurance.types.status_override.StatusOverride"]
    """<p>The decision that now applies to the specified control or requirement. Absent when <code>type</code> is <code>NONE</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PutControlStatusOverrideOutput:
    out: PutControlStatusOverrideOutput = {}  # type: ignore[typeddict-item]
    if data.get("statusOverride") is not None:
        import capo_assurance.types.status_override

        out["status_override"] = capo_assurance.types.status_override._deserialize_cbor(
            data["statusOverride"]
        )
    return out


def _redact_sensitive(value: PutControlStatusOverrideOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "status_override" in value:
        import capo_assurance.types.status_override

        out["status_override"] = capo_assurance.types.status_override._redact_sensitive(
            value["status_override"]
        )
    return out
