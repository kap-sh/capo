"""Generated from Smithy shape ``com.amazonaws.mailmanager#Envelope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.string_list

Envelope = TypedDict(
    "Envelope",
    {
        "helo": NotRequired["str"],
        "from": NotRequired["str"],
        "to": NotRequired["capo_mailmanager.types.string_list.StringList"],
    },
    closed=True,
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Envelope:
    out: Envelope = {}  # type: ignore[typeddict-item]
    if data.get("Helo") is not None:
        out["helo"] = data["Helo"]
    if data.get("From") is not None:
        out["from"] = data["From"]
    if data.get("To") is not None:
        import capo_mailmanager.types.string_list

        out["to"] = capo_mailmanager.types.string_list._deserialize_aws_json_1_0(
            data["To"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Envelope:
    out: Envelope = {}  # type: ignore[typeddict-item]
    if data.get("Helo") is not None:
        out["helo"] = data["Helo"]
    if data.get("From") is not None:
        out["from"] = data["From"]
    if data.get("To") is not None:
        import capo_mailmanager.types.string_list

        out["to"] = capo_mailmanager.types.string_list._deserialize_cbor(data["To"])
    return out
